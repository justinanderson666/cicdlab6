# Lab 06 — Containerize and Deploy a Web App

## Overview
In this lab you will:

- Create a simple Python Flask web application.
- Containerize it with Docker.
- Test locally and push the image to DockerHub.
- Set up GitHub Environments and Secrets.
- Create GitHub Actions for automated deployments (staging/production).
- Test the pipeline and verify rollback behavior.

## Tasks
1. Creating and containerizing the web application
   - Create app files in `app/` (see `app/app.py`).
   - Create `requirements.txt`, `Dockerfile`, and `docker-compose.yml`.
   - Build locally and verify `docker-compose up` serves the app at `http://localhost:8080`.

2. Testing locally and pushing code
   - Run unit tests: `make test`.
   - Initialize Git and push to GitHub.
   - Create a DockerHub repo and push the built image.

3. Set up environments and secrets in GitHub
   - Add `DEPLOY_URL`, `DOCKERHUB_USERNAME`, `DOCKERHUB_TOKEN` as repository secrets.
   - Create `Staging` and `Production` environments.

4. Create automated deployment workflow
   - Add a workflow that builds and pushes the Docker image on push.
   - Add deployment jobs for staging (auto) and production (requires manual approval).

5. Test automated deployment
   - Push to `main` and verify staging deploy.
   - Approve the production deployment and verify a successful deployment.
   - Test rollback by running the rollback workflow branch.

## Checklist
- [ ] Run `make install` to set up local environment.
- [ ] Run `make test` and ensure all tests pass.
- [ ] Build image with `make docker-build`.
- [ ] Push code to GitHub and configure secrets.
- [ ] Verify CI passes and image is pushed to DockerHub.
- [ ] Verify deployments to Staging and Production.

## Expected outcome
A working containerized web app that is built and deployed automatically via GitHub Actions with environment protection for production.
