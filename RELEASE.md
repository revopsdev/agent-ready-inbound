# Release checklist for 1.0

Nothing in this list has been done yet. Each step says who does it.

1. **Owner.** Create the public repository `revopsdev/agent-ready-inbound` on GitHub. Leave it empty.
2. **Owner.** Push this local repository to it (`git remote add origin ...`, then `git push -u origin main`).
3. **Owner.** Connect Zenodo to the repository. The Zenodo GitHub integration belongs to one Zenodo user, linked to one GitHub account. For a repository in an organization:
   - Sign in to Zenodo with the GitHub account that has admin rights on `revopsdev/agent-ready-inbound`.
   - In GitHub, open Settings, then Applications, then Authorized OAuth Apps, then Zenodo. Grant access to the `revopsdev` organization. If the organization restricts third-party apps, approve Zenodo in the organization's settings as its owner.
   - In Zenodo, open the GitHub page, click Sync now, and switch on `revopsdev/agent-ready-inbound`.
   - The Zenodo records will belong to that Zenodo user. Keep using the same account for later releases, or the versions will not join under one concept DOI.
4. **Owner.** Check that `.zenodo.json` is in the repository root. Zenodo uses it instead of `CITATION.cff` for the record's metadata.
5. **Owner.** Create the GitHub release: tag `v1.0`, title "Agent-Ready Inbound 1.0". Zenodo archives the release.
6. **Owner.** In Zenodo, open the new record. Note two DOIs: the concept DOI (all versions) and the version DOI (1.0 only). Check the title, the author, the ORCID, the licence and the related identifiers.
7. **Claude, after the owner gives the DOIs.** Replace `10.5281/zenodo.TBD` in `README.md` with the concept DOI, and add the version DOI. In `CITATION.cff`, uncomment the `doi:` line and fill it in. Add the DOI badge to `README.md`. Commit. The 1.0 record on Zenodo stays as released.
8. **Owner.** Push that commit. Do not make a new GitHub release for it unless a new Zenodo version is wanted.
9. **Claude, after owner approval.** Add the DOI to the site: the framework page, the definition page and the term's structured data. Add a dated changelog entry on the site. Deploy with the usual site procedure.
10. **Owner.** Confirm the work appears on ORCID (https://orcid.org/0009-0007-6846-939X). If the DataCite auto-update is not switched on, add it by hand: Works, Add, Search and link, DataCite, or Add manually with the DOI.
11. **Owner.** Create the Wikidata item, by hand:
    - Label: Agent-Ready Inbound. Description: a short neutral line, for example "checklist for B2B inbound through AI assistants".
    - instance of (P31): conceptual framework (decided 2026-12-08). Look up the current item id on Wikidata before the edit.
    - author (P50): Sharoze Iftikhar (Q140312021).
    - publisher (P123): RevOpsDev, if it has an item.
    - DOI (P356): the concept DOI, in upper case as Wikidata expects.
    - publication date (P577): 2026-12-08, or the date of the Zenodo release if it differs.
    - official website (P856): https://agentreadyinbound.com
    - copyright licence (P275): Creative Commons Attribution 4.0 International.
12. **Claude, after the item exists (Q142417710, created 2026-12-08).** Add the Wikidata item to the site's structured data (`sameAs`), with a dated changelog entry.

## Open decision for step 11

Decided 2026-12-08: "conceptual framework", not "standard" or "technical standard", because the site says the framework is not a web standard. Version decided the same day: 1.0, with the site's about page changed from "a working draft" to "version 1.0, open to revision".
