# Multi-Environment Ticket Management Deployment

Author: Avinash Singh
Repository: https://github.com/avinash-AKSingh/multienv-deployment-Avinash-Singh

## Architecture and Ports
- Frontend (Nginx reverse proxy and dashboard): http://localhost:3000 (container port 3000)
- Development Backend (Flask + Gunicorn): http://localhost:3000/dev/ (host port 3001, APP_ENV=development)
- Production Backend (Flask + Gunicorn): http://localhost:3000/prod/ (host port 3002, APP_ENV=production)
- Network: Docker bridge network multienv_ticket-net

## Quick Start
docker compose up --build -d
docker compose ps

## Verification
- curl.exe http://localhost:3000/dev/health
- curl.exe http://localhost:3000/prod/health
- POST and GET /dev/tickets and /prod/tickets via dashboard or Invoke-RestMethod

## Assumptions and Troubleshooting
- Deployed locally on Windows 11 with Docker Desktop instead of AWS EC2.
- Tickets are stored in memory inside each Flask container and reset on restart.
- Trailing slashes on /dev/ and /prod/ in frontend/nginx.conf strip the prefix before forwarding to Flask.
