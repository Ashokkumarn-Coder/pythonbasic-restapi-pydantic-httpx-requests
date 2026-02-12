## create virtual env 
    python -m venv env_name

## activate virtual activate [windows]
    .\restapi-venv\Scripts\activate
 
## activate virtual activate [mac/linux]
    source restapi-venv/bin/activate

## or install virtualenv package
    pip install virtualenv

## install dependency packages
    pip install -r requirements.txt

## generating the requirements/locked versions
    pip freeze > requirements.txt

## deactivate virtual env
    deactivate
 