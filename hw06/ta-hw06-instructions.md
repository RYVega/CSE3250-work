To run the app locally make sure the credentials are all set up with AWS. After that you can do
run python routes.py 
This should run the flask webapp. 

The Docker commands that I used for this assignment:
docker login 
docker build --tag hw06-python-flask-vega-richard-ryv20001 .
docker run -v ~/.aws/credentials:/root/.aws/credentials:ro -p 5001:5000 hw06-python-flask-vega-richard-ryv20001

docker tag hw06-python-flask-vega-richard-ryv20001:latest 137648417977.dkr.ecr.us-east-1.amazonaws.com/hw06-ecr-repo:latest

aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin 137648417977.dkr.ecr.us-east-1.amazonaws.com

docker push 137648417977.dkr.ecr.us-east-1.amazonaws.com/hw06-ecr-repo:latest

If you are going to run the ecs app after getting the public ip put :5000 after it. 