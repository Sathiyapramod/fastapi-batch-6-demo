* How to create a virtual environment 

python -m venv myenv 
myenv -> <folder_name>

* How to start your virtual environment ??

```
myenv\Scripts\activate
```


* How to deactivate your virtual environment ??
```
deactivate
```

* How to install fastAPI framework inside ?

```
pip install "fastapi[standard]"
```



* How to start your server ?

```
uvicorn main:app --reload
```


* How to know about list of installed packages inside virtual environment ? 

```
pip freeze > requirements.txt
```