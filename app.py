import  streamlit as st
import pandas as pd

df=pd.read_csv('startup_funding_cleaned_inr_crore.csv')

df.drop(columns=['Remarks','amount'],inplace=True)

df.dropna(subset=['StartUp','date','Investor','City','vertical','Round'],inplace=True)
print(df.info())


st.sidebar.title('Startup Dashboard')

option =st.sidebar.selectbox("Select One",['Overall Analysis','StartUP','Investor'])


if option =='Overall Analysis':
    st.title('Overall Analysis')

elif option =='StartUP':
    st.sidebar.selectbox('Select Starup',sorted(df["Startup Name"].unique().tolist()))
    btn1=st.sidebar.button('Find Starup Detils')
    st.title('StartUp Analysis')   

else:     
    st.sidebar.selectbox('Select Starup',sorted(df["Investors Name"].unique().tolist()))
    btn2=st.sidebar.button('Find Investor Detils')
    st.title('Select Starup')
