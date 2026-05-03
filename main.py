import streamlit as stre

import pandas as pd

stre.set_page_config(page_title="Financeiro", page_icon="💰" )

stre.markdown("""
# Boas vindas !

## Nosso APP Financeiro 

#### Espero que você curta a experiência da nossa solução para a organização financeira

              
              
            
""")

# Widget de upload de dados
file_upload = stre.file_uploader(label="Faça upload do arquivo", type=['csv'])

#Verifica se algum arquivo foi feito upload
if file_upload:
    
    # Leitura dos dados
    df = pd.read_csv(file_upload)
    df["Data"] = pd.to_datetime(df["Data"], format ="%d/%m/%Y").dt.date
    
    # Exibiçaõ dos dados no App
    exp1 = stre.expander("Dados Brutos")
    
    
    columns_fmt= {"Valor":stre.column_config.NumberColumn("Valor", format="R$ %f")}
    exp1.dataframe(df, hide_index= True, column_config=columns_fmt)
    
    # Visão Instituição
    exp2 = stre.expander("Instituições")
    
    df_instituicao = df.pivot_table(index="Data", columns="Instituição", values="Valor")
    
    # Abas para diferentes visualizações
    
    tab_data, tab_history, tab_share = exp2.tabs(["Dados", "Histórico", "Distribuição"])
    
    # Exibe Dataframe
    
    with tab_data:
         stre.dataframe(df_instituicao)
         
    # Exibe Distribuição
    with tab_history:
         stre.line_chart(df_instituicao)
    
    
    with tab_share:
        
        # Filtro de data
        date = stre.selectbox("Fitro Data", options = df_instituicao.index)

        # Gráficos de distribuição
        stre.bar_chart(df_instituicao.loc[date])
    
        
    
    
 
   
    
    
    
    
    