# Tasks Checklist

## Task 1: Creating and containerizing the web


- [ ] To create a folder named Lab6 on the Desktop, right-click on the Desktop, click New, then
- [ ] Create the main application file.
- [ ] container { background: white; padding: 3@px; border-radius:
- [ ] header { color: #333; text-align: center; }
- [ ] info { background: #e8f4fd; padding: 15px; border-radius:
- [ ] Status { background: #d4edda; padding: 1@px; border-radius:
- [ ] version { font-size: @.9em; color: #666; }
- [ ] Create requirements file.
- [ ] Create Dockerfile for containerization.
- [ ] RUN pip install --no-cache-dir -r requirements.txt
- [ ] RUN adduser --disabled-password --gecos appuser && \
- [ ] Create Docker Compose for local testing.
- [ ] build: .
- [ ] "8080:5000"
- [ ] ENVIRONMENT=local
- [ ] APP_VERSION=1.0.0
- [ ] DEPLOY_TIME=2025-01-01 12:00:00
- [ ] Verify your file structure. Your VSCode Explorer should now show:


## Task 2: Testing locally and push code to


- [ ] Test the application locally first.
- [ ] Test with Docker.
- [ ] Initialize Git repository.
- [ ] Create GitHub repository.
- [ ] Connect local repository to GitHub.
- [ ] Set up a DockerHub account and repository. Create DockerHub account (if needed).
- [ ] Create the DockerHub repository:
- [ ] Option A: Blue button on dashboard
- [ ] Option B: Click "Repositories" tab, then "Create Repository"
- [ ] Option C: Click "+" icon in top navigation
- [ ] Option D: Go directly to https://hub.docker.com/repository/create
- [ ] Test DockerHub push with your actual username:


## Task 3: Set Up Environments and Secrets in


- [ ] Create Staging Environment:
- [ ] Name: DEPLOY_URL Value: https://staging-demo.example.com
- [ ] Create Production Environment:
- [ ] Name: DOCKER_REGISTRY Value: docker.io
- [ ] Name: DEPLOY URL Value: https://demo.example.com
- [ ] Create DockerHub Access Token:
- [ ] Set up Github Repository Secrets:
- [ ] Add Repository Secrets:
- [ ] Name: DOCKERHUB_USERNAME Value: Your actual DockerHub username (e.g.,
- [ ] Name: DOCKERHUB_TOKEN Value: Your DockerHub access token (or password)


## Task 4: Creating Automated Deployment


- [ ] Create GitHub Actions workflow directory:
- [ ] Create the main deployment workflow:
- [ ] push:
- [ ] staging
- [ ] production
- [ ] test:
- [ ] name: Checkout code
- [ ] name: Set up Python
- [ ] name: Install dependencies
- [ ] run: |
- [ ] name: Test application
- [ ] build:
- [ ] name: Set up Docker Buildx
- [ ] name: Login to DockerHub
- [ ] name: Extract metadata
- [ ] name: Build and push Docker image
- [ ] push: S{{ github.event_name != 'pull_request' }}
- [ ] build-args: |
- [ ] deploy-staging:
- [ ] name: Deploy to Staging
- [ ] name: Run staging tests
- [ ] name: Notify staging deployment
- [ ] deploy-production:
- [ ] name: Deploy to Production
- [ ] name: Run production smoke tests
- [ ] name: Notify production deployment
- [ ] Create a rollback workflow:
- [ ] rollback:
- [ ] name: Rollback deployment
- [ ] name: Verify rollback
- [ ] name: Notify rollback
- [ ] Create a status badge and README:
- [ ] € **Automated Deployment**: Push to main triggers staging deployment
- [ ] @) **Environment Protection**: Production requires manual approval
- [ ] & **Docker**: Containerized application with multi-platform builds
- [ ] (&) **Rollback**: Manual rollback workflow for quick recovery
- [ ] **Monitoring**: Health checks and deployment status
- [ ] ® **Multi-Environment**: Staging and Production environments
- [ ] **Staging**: Auto-deployed on main branch push
- [ ] **Production**: Requires manual approval after staging success
- [ ] **DockerHub**: [YOUR_DOCKERHUB_USERNAME/flask-deployment-
- [ ] Go to **Actions** tab
- [ ] Select **Build and Deploy** workflow
- [ ] Click **Run workflow**
- [ ] Choose environment and options
- [ ] Select **Rollback Deployment** workflow
- [ ] Choose environment and previous version
- [ ] Push to main > Tests > Build Image > Deploy Staging > (Approval) > Deploy Production


## Task 5: Testing Automated Deployment


- [ ] Test complete build and run cycle:
- [ ] Commit and push the workflows:
- [ ] Monitor the automatic deployment:
- [ ] Observe the deployment flow:
- [ ] Build Phase:
- [ ] Test manual approval for production:
- [ ] Test manual workflow dispatch:
- [ ] Environment: Choose staging or production
- [ ] Force deploy: Check or uncheck
- [ ] Test the rollback workflow:
- [ ] Environment: Choose staging
- [ ] Test deployment failure and recovery:
- [ ] View deployment history:
- [ ] Understanding workflow outputs:
- [ ] Build and Deploy
- [ ] test
- [ ] build
- [ ] deploy-staging
- [ ] deploy-production (after approval)
- [ ] Verify DockerHub Integration:
- [ ] Final file structure:
- [ ] STOP

