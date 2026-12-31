# Demo deployment

A public demo should use only synthetic data. Do not upload real patient statements or EOBs to a public hosted instance.

## Streamlit Community Cloud

1. Push this repository to GitHub.
2. In Streamlit Community Cloud, create a new app and select this repository.
3. Choose the `main` branch and `app.py` as the entry point.
4. Deploy. Dependencies are listed in `requirements.txt`.
5. Test the deployed app using the synthetic example in [DEMO_WALKTHROUGH.md](DEMO_WALKTHROUGH.md).

## Privacy warning

This prototype has no authentication, access controls, tenant isolation, or compliance certification. A public deployment is for demonstration with synthetic data only. Do not use it to process protected health information (PHI) or real patient documents. A real-world service would need a dedicated privacy/security architecture and legal/compliance review before handling PHI.
