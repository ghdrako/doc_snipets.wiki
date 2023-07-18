To have a distinct Python interpreter for your project, you can use conda to manage
the virtual environments.
```
conda create -n taskier-env python=3.10.4 streamlit=1.10.0  
```
```
conda create name myenv python=3.10.9
conda activate myenv
conda install tensorflow
conda install scikit-learn
conda install matplotlib
conda install seaborn
conda install pandas
conda install xgboost
conda install jupyter
jupyter notebook
conda list # check the list of all packages installed in the current environment
conda deactivate
conda env list #  list of all environments 