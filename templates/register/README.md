# Registering the NAMHub Sage templates

This folder holds a script for Sage to run with its own account. The generator of this release never ran it and made
no Synapse call.

## What you need

- Python 3.9 or later, with no extra package (the script uses the standard library only).
- A Synapse personal access token with permission to create schemas in the organization `NAMhub`, set in the
  environment variable `SYNAPSE_AUTH_TOKEN` of the host that runs the script. The script reads the token from there
  only. No token is in this package and the script never prints or writes one.

## Steps

1. Dry-run. Synapse validates every schema without registering it:

   `python3 register_namhub_templates.py --i-am-registering-as NAME`

   Replace NAME with the account holder who is running it. The script refuses without this argument, before it
   imports a network library or reads the environment.

2. Register, after a clean dry-run. The schemas are immutable once registered:

   `python3 register_namhub_templates.py --i-am-registering-as NAME --mode register --yes`

3. Validate. Bind one registered schema to one entity and read the entity's validation result:

   `python3 register_namhub_templates.py --i-am-registering-as NAME --mode validate --entity-id synNNN --template NAMHubImagingAssay`

   Binding changes the entity: an entity holds one schema at a time.

The script checks each schema file against the sha256 in `REGISTRATION_MANIFEST.json` before it sends anything.
Registration order is the order in that manifest; no schema refers to another, so there is no dependency.

## What the script calls

`POST /schema/organization`, `POST /schema/type/create/async/start` (with `dryRun`), `GET /schema/type/create/async/get/{token}`,
`PUT /entity/{id}/schema/binding` and `GET /entity/{id}/schema/validation`. The endpoint, the identifier form
`NAMhub-<Name>-<semver>` and the keyword list were pinned from Synapse's REST documentation as read on
2026-11-09 and are not verified by this release.

## Questions for Sage

1. Is `NAMhub` the organization the schemas are to be registered under, and who holds it?
2. Who registers, and from which account?
3. Does the dry-run accept all 16 schemas? Please send any message it returns.
4. Are the Sage-pattern choices right: two NAM description templates (NAM*), 14 assay data file templates (AssayFile*), and seven portal tables shipped as mappings onto Sage's nam-hub-models, not as templates?
5. Which of the value lists marked `new` (values the landscape declares and no Sage list holds) should Sage adopt?
