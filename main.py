import streamlit as st
import random
import string


bhsec= random.choices(string.ascii_uppercase,k=2)
khsec=random.choices(string.ascii_lowercase,k=2)
dgsec=random.choices(string.digits,k=2)
sysec=random.choices(string.punctuation,k=2)

sifre=bhsec+khsec+dgsec+sysec

random.shuffle(sifre)

sifre=''.join(sifre)

a=st.button('yenile')
if a:
    st.balloons()
st.write(sifre)

