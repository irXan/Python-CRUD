import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.DataFrame({
    'Category' : ['BTC', 'SOL', 'ETH', 'SHITCOIN'],
    'Open' : [10, 12, 8, 11],
    'High' : [12, 15, 10, 13],
    'Low' : [8, 10, 6, 9],
    'Close' : [11, 14, 7, 12]
})

plt.style.use('dark_background')
plt.figure(figsize=(10,6))

for i in range(len(df)):
    color = '#00ff9f' if df['Close'][i] >= df['Open'][i] else '#ff4d4d'

    plt.plot([i,i], [df['Low'][i], df['High'][i]], color = color)
    plt.bar(i, df['Close'][i] - df['Open'][i],
            bottom= df['Open'][i],
            color=color,
            width=0.5
        )

plt.xticks(range(len(df)), df['Category'])

plt.title('CandleStick Stylen (Trading Pattern)')
plt.grid('alpha=0.3')

plt.tight_layout()
plt.show()