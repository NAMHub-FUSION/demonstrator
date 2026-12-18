#!/usr/bin/env python3
"""Register the NAMHub Sage templates with Synapse: dry-run, register, validate.

Usage:
  register_namhub_templates.py --i-am-registering-as NAME [--mode dry-run|register|validate]
      [--endpoint URL] [--release-dir DIR] [--entity-id synNNN --template NAME] [--yes]

This script is a product file for Sage to run with its own account. It is not run by the build.
It refuses, before it imports a network library or reads the environment, unless --i-am-registering-as
is given. The Synapse token is read only from the environment variable SYNAPSE_AUTH_TOKEN, on the host
that runs the script, and is never printed or written.

  dry-run   (default) ask Synapse to validate each schema without registering it
  register  create the organization if needed, then register each schema (needs --yes)
  validate  bind one registered schema to one entity and print the entity's validation result
"""
import json
import os
import sys

DEFAULT_ENDPOINT = "https://repo-prod.prod.sagebase.org/repo/v1"
TOKEN_ENV = "SYNAPSE_AUTH_TOKEN"
REFUSAL = "refused: pass --i-am-registering-as NAME to say who is registering; nothing was read or sent"
FLAGS = ("--mode", "--endpoint", "--release-dir", "--entity-id", "--template")


def parse(argv):
    opts = {"who": None, "mode": "dry-run", "endpoint": DEFAULT_ENDPOINT, "release_dir": None,
            "entity_id": None, "template": None, "yes": False, "help": False}
    i = 0
    while i < len(argv):
        a = argv[i]
        if a in ("-h", "--help"):
            opts["help"] = True
        elif a == "--yes":
            opts["yes"] = True
        elif a == "--i-am-registering-as" and i + 1 < len(argv):
            opts["who"] = argv[i + 1]
            i += 1
        elif a in FLAGS and i + 1 < len(argv):
            opts[a[2:].replace("-", "_")] = argv[i + 1]
            i += 1
        else:
            opts["bad"] = a
        i += 1
    return opts


def sha256_file(path):
    import hashlib
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def load_manifest(release_dir):
    with open(os.path.join(release_dir, "REGISTRATION_MANIFEST.json")) as fh:
        manifest = json.load(fh)
    out = []
    for t in manifest["register_order"]:
        path = os.path.join(release_dir, t["file"])
        if sha256_file(path) != t["sha256"]:
            raise SystemExit("refused: %s differs from REGISTRATION_MANIFEST.json" % t["file"])
        with open(path) as fh:
            out.append((t, json.load(fh)))
    return manifest, out


def create_request(schema, dry_run):
    return {"concreteType": "org.sagebionetworks.repo.model.schema.CreateSchemaRequest",
            "schema": schema, "dryRun": bool(dry_run)}


def call(method, url, token, body=None):
    import urllib.error
    import urllib.request
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", "Bearer " + token)
    req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            raw = resp.read().decode("utf-8")
            return resp.status, (json.loads(raw) if raw else {})
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", "replace")
        try:
            return exc.code, json.loads(raw)
        except ValueError:
            return exc.code, {"reason": raw[:300]}


def run_async(endpoint, token, schema, dry_run):
    import time
    status, body = call("POST", endpoint + "/schema/type/create/async/start", token, create_request(schema, dry_run))
    if status != 201 and status != 200:
        return status, body
    job = body.get("token")
    for _ in range(60):
        status, body = call("GET", endpoint + "/schema/type/create/async/get/" + str(job), token)
        if status != 202:
            return status, body
        time.sleep(2)
    return 408, {"reason": "the job did not finish in time"}


def main(argv=None):
    opts = parse(list(sys.argv[1:] if argv is None else argv))
    if opts["help"]:
        print(__doc__)
        return 0
    if not opts["who"]:
        print(REFUSAL, file=sys.stderr)
        return 2
    if "bad" in opts:
        print("refused: unknown argument " + opts["bad"], file=sys.stderr)
        return 2
    token = os.environ.get(TOKEN_ENV, "")
    if not token:
        print("refused: set %s in the environment of this host" % TOKEN_ENV, file=sys.stderr)
        return 2
    release_dir = opts["release_dir"] or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    manifest, templates = load_manifest(release_dir)
    endpoint = opts["endpoint"].rstrip("/")
    print("registering as %s, mode %s, organization %s" % (opts["who"], opts["mode"], manifest["organization"]))
    if opts["mode"] == "validate":
        if not opts["entity_id"] or not opts["template"]:
            print("refused: validate needs --entity-id and --template", file=sys.stderr)
            return 2
        match = [t for t, _ in templates if t["name"] == opts["template"]]
        if not match:
            print("refused: no template named " + opts["template"], file=sys.stderr)
            return 2
        status, body = call("PUT", endpoint + "/entity/%s/schema/binding" % opts["entity_id"], token,
                            {"entityId": opts["entity_id"], "schema$id": match[0]["id"]})
        print("bind: HTTP %d" % status)
        status, body = call("GET", endpoint + "/entity/%s/schema/validation" % opts["entity_id"], token)
        print("validation: HTTP %d %s" % (status, json.dumps(body)[:600]))
        return 0 if status == 200 else 1
    dry = opts["mode"] != "register"
    if not dry:
        if not opts["yes"]:
            print("refused: register changes Synapse; add --yes after a clean dry-run", file=sys.stderr)
            return 2
        status, body = call("POST", endpoint + "/schema/organization", token, {"organizationName": manifest["organization"]})
        print("organization: HTTP %d" % status)
    failed = 0
    for t, schema in templates:
        status, body = run_async(endpoint, token, schema, dry)
        ok = status == 200
        failed += 0 if ok else 1
        print("%s %s: HTTP %d%s" % ("dry-run" if dry else "register", t["id"], status, "" if ok else " " + json.dumps(body)[:300]))
    print("%d of %d templates %s" % (len(templates) - failed, len(templates), "passed the dry-run" if dry else "registered"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
