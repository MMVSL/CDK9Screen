#!/usr/bin/env python3
# -*- coding: utf-8 -*-

print("""
                                                                                  
 ,-----.,------.  ,--. ,--. ,---.      ,---.                                      
'  .--./|  .-.  \ |  .'   /| o   \    '   .-'  ,---.,--.--. ,---.  ,---. ,--,--,  
|  |    |  |  \  :|  .   ' `..'  |    `.  `-. | .--'|  .--'| .-. :| .-. :|      \ 
'  '--'\|  '--'  /|  |\   \ .'  /     .-'    |\ `--.|  |   \   --.\   --.|  ||  | 
 `-----'`-------' `--' '--' `--'      `-----'  `---'`--'    `----' `----'`--''--' 

University of Pisa - Department of Pharmacy - MMVSL https://www.mmvsl.it/wp/                                                                         
      
      """)

import argparse
parser = argparse.ArgumentParser(description="Machine learning model to predict the potential inhibitory activity of small molecules against human CDK9.")
parser.add_argument("--in_csv", "-in", help="Input csv. Must contain SMILES column")
parser.add_argument("--out_csv", "-out", help="Output csv. Predicitions will be saved in a column named Out_predictions")
args = parser.parse_args()

in_csv, out_csv = args.in_csv, args.out_csv


import pandas as pd
from rdkit import Chem
import numpy as np
import joblib
from sklearn.gaussian_process import GaussianProcessClassifier
from sklearn.gaussian_process.kernels import Matern


df = pd.read_csv(in_csv)
X = np.stack([Chem.RDKFingerprint(Chem.MolFromSmiles(smi),fpSize=1024) for smi in df["SMILES"]])
m = joblib.load("model.dump")
df["Out_predictions"] = m.predict(X)
df.to_csv(out_csv, index=False)
print("Results saved as ", out_csv)