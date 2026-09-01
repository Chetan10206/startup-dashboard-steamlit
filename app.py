import  streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# small data cleaing
df=pd.read_csv('startup_funding_final_simple_clean.csv')
df.drop(columns=['Remarks','amount'],inplace=True)
df.set_index('Sr No', inplace=True)
df.dropna(subset=['StartUp','date','Investor','City','vertical','Round'],inplace=True)

df['date'] = pd.to_datetime(df['date'])
df['year'] = df['date'].dt.year
#######################





# start of project
def selected_investor(name):
    st.subheader(name)
    lastest=df[df['Investor'].str.contains(name)][['StartUp','date','Investor','City','vertical','Round','amount_inr_crore']].head()
    st.subheader('Most recent investment')
    st.dataframe(lastest)
    st.subheader('Biggest Investment')
    investment= df[df['Investor'].str.contains(name)].groupby('StartUp')['amount_inr_crore'].sum().sort_values(ascending=False).head(5)
    st.dataframe(investment)
    st.text('* 0 = amount not disclosed * ')
    col1 ,col2=st.columns(2)
    with col1:
        invested=df[df['Investor'].str.contains(name)].groupby('vertical')['amount_inr_crore'].sum()
        
        st.subheader('Biggest investment')
        fig1,ax1=plt.subplots()
        ax1.pie(invested,labels=invested.index,autopct="%0.01f%%")
        
        st.pyplot(fig1)
        
    with col2:
        general_sector_invested=df[df['Investor'].str.contains(name)].groupby('vertical')['amount_inr_crore'].sum()

        st.subheader('Sectore invested in')
        fig1,ax1=plt.subplots()
        ax1.pie(general_sector_invested,labels=general_sector_invested.index,autopct="%0.01f%%")

        st.pyplot(fig1)


    year=df[df['Investor'].str.contains(name)].groupby('year')['amount_inr_crore'].sum()

    st.subheader('Year on Year ')
    st.subheader('Sectore invested in')
    fig1,ax1=plt.subplots()
    ax1.plot(year.index, year.values)
    
    st.pyplot(fig1)




###############################





st.sidebar.title('Startup Dashboard')

option =st.sidebar.selectbox("Select One",['Overall Analysis','StartUP','Investor'])


if option =='Overall Analysis':
    st.title('Overall Analysis')

elif option =='StartUP':
    st.sidebar.selectbox('Select Starup',sorted(df["StartUp"].unique().tolist()))
    btn1=st.sidebar.button('Find Starup Detils')
    st.title('StartUp Analysis')   

else:     

    name=st.sidebar.selectbox('Select Investor',sorted(set(df["Investor"].str.replace('&', ',').str.split(',').sum())))
    btn2=st.sidebar.button('Find Investor Detils')
    st.title('Select Starup')
    if btn2:
        selected_investor(name)
        
        


    
