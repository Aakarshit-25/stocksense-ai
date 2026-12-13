import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

st.set_page_config(page_title='StockSense AI', page_icon='📊', layout='wide')
st.markdown("""<style>
[data-testid="stMetric"] {background:#142132;border:1px solid #26394b;border-radius:14px;padding:18px;}
[data-testid="stSidebar"] {border-right:1px solid #26394b;}
.block-container {padding-top:3rem;}
</style>""",unsafe_allow_html=True)
st.sidebar.markdown("### ◈ StockSense AI")
st.title("◈ StockSense AI")
st.caption("Created by Aakarshit Arora")
st.caption('FINANCIAL INTELLIGENCE / Historical analytics & machine learning research')
companies={'Reliance Industries':'RELIANCE.NS','TCS':'TCS.NS','Infosys':'INFY.NS','HDFC Bank':'HDFCBANK.NS','ITC':'ITC.NS','Bharti Airtel':'BHARTIARTL.NS'}
company=st.sidebar.selectbox('Company',list(companies))
period=st.sidebar.selectbox('Historical period',['6mo','1y','2y','5y'],index=1)
page=st.sidebar.radio('Explore',['Overview','AI Analysis','Company Comparison','About'])
@st.cache_data(ttl=3600)
def history(name,period):
    return yf.Ticker(companies[name]).history(period=period,auto_adjust=True).sort_index()

def chart(title):
    f=go.Figure()
    f.update_layout(title=title,template='plotly_dark',height=480,hovermode='x unified',yaxis_title='Adjusted price (INR)')
    return f

try:
    if page=='Overview':
        d=history(company,period)
        if len(d)<3: st.warning('Insufficient data. Try another period.'); st.stop()
        p=d.Close
        a,b,c,e=st.columns(4)
        a.metric('Latest adjusted close',f'₹{p.iloc[-1]:,.2f}')
        b.metric('Historical return',f'{(p.iloc[-1]/p.iloc[0]-1)*100:.2f}%')
        c.metric('Highest close',f'₹{p.max():,.2f}')
        e.metric('Annualised volatility',f'{p.pct_change().std()*np.sqrt(252)*100:.2f}%')
        st.subheader(company+' | Market overview')
        mode=st.radio('Chart style',['Line','Candlestick'],horizontal=True)
        averages=st.checkbox('Show moving averages',value=True)
        f=chart(company+' | Historical trends')
        if mode=='Candlestick':
            f.add_trace(go.Candlestick(x=d.index,open=d.Open,high=d.High,low=d.Low,close=d.Close,name='Adjusted OHLC',increasing_line_color='#00D4AA',decreasing_line_color='#F87171'))
        f.update_layout(xaxis_rangeslider_visible=False,paper_bgcolor='#080F19',plot_bgcolor='#080F19')
        for name,series,color in [('Adjusted close',p,'#00D4AA'),('20-day average',p.rolling(20).mean(),'#FFB547'),('50-day average',p.rolling(50).mean(),'#648FFF')]:
            if (name=='Adjusted close' and mode=='Line') or (name!='Adjusted close' and averages):
                f.add_scatter(x=d.index,y=series,name=name,line=dict(color=color))
        st.plotly_chart(f,use_container_width=True)
        st.caption('Data through '+str(d.index[-1].date())+' • Yahoo Finance via yfinance')
        with st.expander('Understand these statistics',expanded=True):
            change=(p.iloc[-1]/p.iloc[0]-1)*100
            st.write(f'Over the selected period, the adjusted closing price changed by {change:+.2f}%. Volatility describes historical price fluctuations, not a forecast.')
            st.write('Moving averages smooth daily fluctuations. Candlesticks show the adjusted open, high, low and close for each trading day.')
        st.subheader('Trading volume')
        st.bar_chart(d.Volume)
    elif page=='AI Analysis':
        st.subheader('Random Forest | Historical experiment')
        d=history(company,'5y').copy()
        for n in [10,20,50]: d[f'MA{n}']=d.Close.rolling(n).mean()
        d['Return']=d.Close.pct_change()
        d['Target']=d.Close.shift(-1)
        d['TargetDate']=d.index.to_series().shift(-1)
        features=['Close','MA10','MA20','MA50','Return','Volume']
        d=d.dropna(subset=features+['Target','TargetDate'])
        if len(d)<100: st.warning('Insufficient training data.'); st.stop()
        split=int(len(d)*.8)
        train,test=d.iloc[:split-1],d.iloc[split:]
        model=RandomForestRegressor(n_estimators=100,random_state=42,n_jobs=-1)
        model.fit(train[features],train.Target)
        pred=model.predict(test[features])
        mae=mean_absolute_error(test.Target,pred)
        base=mean_absolute_error(test.Target,test.Close)
        a,b,c=st.columns(3)
        a.metric('AI mean absolute error',f'₹{mae:.2f}')
        b.metric('Baseline error',f'₹{base:.2f}')
        c.metric('Test observations',len(test))
        st.caption('Lower mean absolute error indicates better historical estimation.')
        st.info('AI outperformed the baseline in this test.' if mae<base else 'The simple baseline matched or outperformed AI in this test.')
        f=chart('Actual versus estimated next-day prices')
        f.add_scatter(x=test.TargetDate,y=test.Target,name='Actual',line=dict(color='#00D4AA'))
        f.add_scatter(x=test.TargetDate,y=pred,name='AI estimate',line=dict(color='#FFB547'))
        st.plotly_chart(f,use_container_width=True)
        st.subheader('How the experiment works')
        st.write('Training uses older observations; testing uses later observations. The baseline assumes the next closing price equals the current closing price. Each estimate uses information available at the preceding close.')
        st.caption('Historical experiment only. Not a future forecast or investment recommendation. Adjusted historical data may be revised.')
    elif page=='Company Comparison':
        selected=st.multiselect('Companies',list(companies),default=list(companies)[:3])
        if not selected: st.stop()
        prices=pd.concat([history(n,period).Close.rename(n) for n in selected],axis=1).dropna()
        if prices.empty: st.warning('No common trading dates.'); st.stop()
        f=chart('Relative historical performance')
        f.update_yaxes(title='Indexed value (start = 100)')
        for n in selected: f.add_scatter(x=prices.index,y=100*prices[n]/prices[n].iloc[0],name=n)
        st.plotly_chart(f,use_container_width=True)
        st.caption('All series start at 100 on the same trading date for a fair comparison.')
    else:
        st.subheader('About StockSense AI')
        st.write('An educational prototype exploring how data science can simplify financial information. It combines historical charts, descriptive statistics, company comparisons and a Random Forest experiment.')
        st.write('Tools: Python, Streamlit, Pandas, NumPy, Plotly, yfinance and scikit-learn. Developed with AI coding assistance.')
        st.write('Limitations: historical data cannot guarantee future results; the model may underperform simple baselines; data availability depends on the provider.')
except Exception as exc:
    st.error(f'Unable to complete analysis: {exc}. Check your internet connection or try another company.')
