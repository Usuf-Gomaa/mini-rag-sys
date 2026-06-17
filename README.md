# mini-rag-sys-Gomaa
This is a minimal implementation of the RAG model for question answering. 

## Requirment 
- puthon 3.8 or later 

#### installing python using Miniconda 
1)Download and install MiniConda from [here](https://www.anaconda.com/docs/getting-started/miniconda/main#quick-command-line-install)

2)Create a new environment using the following command:
```bash 
$ conda create -n mini-rag python=3.8
```
3) Activate the enviroment: 
```bash 
$ conda activate mini-rag 
```

### (optional) setup you command line for better readability 
```bash
export PS1="\[\033[01;32m\]\u@\h:\w\n\[\033[00m\]\$ "
```
## install the required packages 

```bash
$ pip install -r requirments.txt

```
### setup the enviroment variables

```bash 
$ cp .env.example.env
```
set your enviroment variables in the `.env` file. like `OPENAI_APK_KEY` value.

## Run the fastAPI server 
```bash
$ ~/miniconda3/envs/mini-rag-app/bin/python3 -m uvicorn main:app --reload --host 0.0.0.0 --port 5000 
```
## POSTMAN COLLECTION 

DOwnload the POSTMAN collection from [/assets/mini-rag-app.postman_collection.json](/assets/mini-rag-app.postman_collection.json)

## Run Docker Compose Services

```bash 
$ cd docker
$cp.env.example .env
```

- update `.env` with your credentials 



```bash