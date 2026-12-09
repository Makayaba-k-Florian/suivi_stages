# AGENTS.md: suivi-stages Django project

## Quickstart

- **Activate venv**: `source .venv/bin/activate` (or use the project's env)
- **Run server**: `python manage.py runserver`
- **Create migrations**: `python manage.py makemigrations stages` then `python manage.py migrate`
- **Shell**: `python manage.py shell`

## Test commands

- **Run all tests**: `python -m pytest`
- **Run with coverage**: `python -m pytest --cov=stages`
- **Run a single test file**: `python -m pytest tests/test_entreprise.py tests/test_formulaire.py`
- **Run a single test**: `python -m pytest tests/test_formulaire.py::test_un_etudiant_candidate_en_son_propre_nom`

## Authentication & authorization quirks

- **`publier_offre`**: Requires `@login_required`. Creates an `Offre` linked to an `Entreprise` by ID. The form uses `OffreForm` which includes a `ModelMultipleChoiceField` for `competences`. *Always login first; the view will redirect to `/comptes/login/` for anonymous access.*
- **`candidater_offre`**: Requires `@login_required` + `@permission_required("stages.add_candidature")`. Only `Etudiant` users can apply. The view gets the `Etudiant` via `get_object_or_404(Etudiant, user=request.user)` — if the user has no linked `Etudiant` profile, it 404s.
- **`changer_statut`**: Requires `@login_required` + `@permission_required("stages.change_candidature")`. Only `TuteurEntreprise` associated with the offer's entreprise can change status. The queryset filter is `Candidature.objects.get(pk=..., offre__entreprise__tuteurs__user=user)` — the user must be a tutor linked to the entreprise.
- **Anonymous access**: All write views redirect to `/comptes/login/` (settings `LOGIN_URL = "login"`). Anonymous POST to `publier_offre` or `changer_statut` creates nothing and redirects to login.

## Model notes

- `Offre.clean()` validates: `date_debut < date_fin` and `nb_places > 0`. Call `full_clean()` in forms/views to trigger it.
- `Candidature` has a **unique constraint** on `(etudiant, offre)` — duplicate applications are prevented at the DB level; the view also checks `Candidature.objects.get(etudiant=etudiant, offre=offre)` and redirects to detail if one already exists.
- `Etudiant` extends `Personne` (abstract). `Personne.Meta.ordering = ["nom"]` propagates to `Etudiant`.
- `Competence.libelle` uses `TextChoices` with a large set of pre-defined values (fastapi, python, django, java, c, php, html_css, javascript, sql, postgresql, mysql, git, linux, reseaux, algorithmique). When creatingcompetences, use the exact choice keys (e.g. `Competence.PYTHON`).
- `Sexe` choices on `Personne`: `FEMME="F"`, `HOMME="M"`.

## Project structure

- **App**: `stages/` — all app code is inside this directory.
- **Models**: `stages/models/` — `entreprise.py`, `etudiant.py`, `offre.py`, `candidature.py`, `personne.py`, `competence.py`, `tuteur_entreprise.py`, `stage.py`.
- **Views**: `stages/views/` — split into `offres.py`, `entreprises.py`, `candidature.py`. Exported from `stages/views/__init__.py`.
- **URLs**: `stages/urls.py` — namespace `stages`. Project-level `suivi_stages/urls.py` includes `stages.urls` under `""` and `comptes/` for auth.
- **Templates**: `stages/templates/stages/` — HTML templates.
- **Forms**: `stages/forms.py` — `OffreForm`, `CandidatureForm`, `StatutCandidatureForm`.

## CI / test prerequisites

- Tests use `pytest`, `pytest-django`, `pytest-cov`.
- The `DJANGO_SETTINGS_MODULE` is `suivi_stages.settings` (configured in `pyproject.toml`).
- Conftest fixtures (`entreprise`, `etudiant`, `tuteur`, `offre1`) are shared across test files and require a `db` fixture.
- Tests assert redirect locations starting with `/comptes/login/` for anonymous access.
- Test `test_un_tuteur_concurent_en_peut_approuver_une_candidature` expects **404** when a non-associated tutor tries to approve — this is intentional behavior (not a bug), enforced by the queryset filter in `changer_statut`.

## Common gotchas

- **Migrations**: After adding/modifying models, run `makemigrations` and `migrate`. SQLite is the default DB — schema changes may not be picked up until migrations are applied.
- **`OffreForm`** uses `ModelMultipleChoiceField` for `competences` — ensure `competences` are saved with `form.save_m2m()` after `form.save(commit=False)` (the view already does this correctly).
- **`CandidatureForm`** uses `SelectDateWidget(years=range(2020, 2031))` — when submitting `date_depot`, the year range must include the submitted year or the form will fail validation.
- The `uv.lock` file pins dependencies — use `uv` or `pip` to keep them in sync; `pyproject.toml` defines `dev = [pytest, pytest-cov, pytest-django]`.
- `.python-version` sets `3.14` — ensure the Python version matches when running tests or the venv.
## TDD methodology (Rouge → Vert → Refactore)

Follow the strict TDD cycle for new features or bug fixes:

- **Rouge**: Write the test first. Run `python -m pytest` and verify it fails (e.g. `ImportError`, `AssertionError`, or a missing view/function). No production code should pass the test yet.
- **Vert**: Write the minimum production code to make the test pass. Keep it simple — avoid over-engineering, extra features, or premature optimisation. Run the test again to confirm it now passes.
- **Refactore**: Clean up the production code and test if needed, while keeping all tests green. Restructure, rename variables, inline small helpers, but do not add new functionality. After refactoring, run the full test suite to ensure nothing broke.
