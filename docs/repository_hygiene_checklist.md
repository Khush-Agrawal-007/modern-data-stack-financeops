# Repository Hygiene Checklist

This checklist defines the quality standards that must be verified before pushing updates or publishing releases of the **Vyapar360: Modern Data Stack FinanceOps Platform**.

---

## 1. Secrets and Security Controls
- [ ] **No `.env` File Committed:** Validate that no `.env` file containing database passwords, host ports, or system credentials has been tracked. Run `git status` to verify.
- [ ] **No Secrets in Source Code:** Ensure that all Python scripts, SQL files, and YAML configurations retrieve connection strings from environment variables (`os.environ`) rather than hardcoding credentials.
- [ ] **No Secrets in Documentation:** Check `README.md`, `reports/`, and `docs/` to confirm that no real IP addresses, server passwords, or email addresses are documented.

---

## 2. Directory and Cache Ignoration
- [ ] **Data Files Ignored:** Verify that raw retail transactions (`Online_Retail.xlsx` and raw `.csv` dumps) are properly excluded. Staged directories must not contain data files in `data/raw/*` or `data/processed/*`.
- [ ] **Python Caches Ignored:** Ensure that no `__pycache__/` or `.pyc` files are staged.
- [ ] **Jupyter Notebook Checkpoints Ignored:** Confirm that local `.ipynb_checkpoints/` directories are absent from the Git tracking index.
- [ ] **dbt Compiles Ignored:** Check that the `target/`, `logs/`, and `dbt_packages/` folders in `dbt/vyapar360_analytics/` are excluded.
- [ ] **System Temporary Files Ignored:** Validate that OS garbage files like `.DS_Store` or `Thumbs.db` are blocked.

---

## 3. Portfolio Asset Hygiene
- [ ] **Screenshots Compressed:** Ensure that any visual asset uploaded to `dashboards/screenshots/` is optimized and compressed (<1MB) to keep the repository compact.
- [ ] **No Fake Claims:** The README and Phase reports must report the state of the `.pbix` dashboard honestly. If it is currently pending manual creation, it must be stated clearly, rather than claiming a completed file exists when it does not.
- [ ] **Image Links Verified:** Check that all absolute or relative image paths in `README.md` and `docs/dashboard_guide.md` point to valid directories and active files.

---

## 4. Documentation and Auditing completeness
- [ ] **Phase-Gated Reports Exist:** Verify that all 8 historical execution reports are written in `reports/` with correct statistical validation counts matching exactly across layers.
- [ ] **License Present:** Check that a valid `LICENSE` (e.g., MIT) is in the root directory.
- [ ] **Changelog Maintained:** Confirm that `CHANGELOG.md` is present in the root folder and outlines all phases up to the current release version.
- [ ] **Version Identifier Created:** Ensure that the `VERSION` file exists in the root folder containing the current release version string.
- [ ] **Setup Guides Executable:** Ensure that the step-by-step reproduction instructions in the `README.md` are accurate, clean, and tested.
