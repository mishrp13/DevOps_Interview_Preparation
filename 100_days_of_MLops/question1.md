```
The xFusionCorp Industries data science team requires a standardized Python environment for their new machine learning project. Set up a virtual environment on the controlplane host that includes all necessary ML libraries.


The work is done on the controlplane host under /root/code/.

The end state must satisfy the following:

a Python virtual environment named ml-env exists under /root/code/ (the directory /root/code/ml-env, created with python3);
the environment has numpy, pandas, scikit-learn, and matplotlib installed;
a requirements.txt capturing the packages installed in that environment, each pinned to its exact version (name==version, the format pip freeze writes), is saved at /root/code/requirements.txt.



sol:

Run the following on the controlplane host:
mkdir -p /root/code

python3 -m venv /root/code/ml-env

/root/code/ml-env/bin/python -m pip install --upgrade pip

/root/code/ml-env/bin/python -m pip install numpy pandas scikit-learn matplotlib

/root/code/ml-env/bin/python -m pip freeze > /root/code/requirements.txt


Verify the setup
Run:
/root/code/ml-env/bin/python -m pip list

cat /root/code/requirements.txt

/root/code/ml-env/bin/python -c "import numpy, pandas, sklearn, matplotlib; print('All ML libraries installed successfully')"


Expected end state
/root/code/
├── ml-env/
│   ├── bin/
│   ├── lib/
│   └── pyvenv.cfg
└── requirements.txt