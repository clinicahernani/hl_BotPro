import pandas as pd
import pandas_ta as ta

class TechnicalIndicators:
    def __init__(self):
        self.log_name = "INDICATORS"

    def get_all_indicators(self, df):
        """
        Recebe um DataFrame com colunas ['open', 'high', 'low', 'close', 'volume']
        e retorna o DataFrame recheado com 50+ indicadores.
        """
        # Garante que os nomes das colunas estão em minúsculas para o pandas_ta
        df.columns = [x.lower() for x in df.columns]
        
        # --- 1. INDICADORES DE TENDÊNCIA (TREND) ---
        # Médias Móveis de curto, médio e longo prazo
        df['EMA_9'] = ta.ema(df['close'], length=9)
        df['EMA_21'] = ta.ema(df['close'], length=21)
        df['SMA_50'] = ta.sma(df['close'], length=50)
        df['SMA_200'] = ta.sma(df['close'], length=200)
        
        # ADX (Força da Tendência) e DMI
        adx = ta.adx(df['high'], df['low'], df['close'], length=14)
        df = pd.concat([df, adx], axis=1)
        
        # SuperTrend
        st = ta.supertrend(df['high'], df['low'], df['close'], length=7, multiplier=3)
        df = pd.concat([df, st], axis=1)

        # --- 2. OSCILADORES (MOMENTUM) ---
        df['RSI_14'] = ta.rsi(df['close'], length=14)
        df['CCI_14'] = ta.cci(df['high'], df['low'], df['close'], length=14)
        df['MFI_14'] = ta.mfi(df['high'], df['low'], df['close'], df['volume'], length=14)
        
        # MACD
        macd = ta.macd(df['close'], fast=12, slow=26, signal=9)
        df = pd.concat([df, macd], axis=1)
        
        # Stochastic Oscillator
        stoch = ta.stoch(df['high'], df['low'], df['close'], k=14, d=3, smooth_k=3)
        df = pd.concat([df, stoch], axis=1)

        # --- 3. VOLATILIDADE ---
        # Bollinger Bands
        bbands = ta.bbands(df['close'], length=20, std=2)
        df = pd.concat([df, bbands], axis=1)
        
        # ATR (Average True Range) - Crucial para o Position Sizing Dinâmico
        df['ATR_14'] = ta.atr(df['high'], df['low'], df['close'], length=14)
        
        # Keltner Channels
        kc = ta.kc(df['high'], df['low'], df['close'], length=20, scalar=2)
        df = pd.concat([df, kc], axis=1)

        # --- 4. VOLUME ---
        df['OBV'] = ta.obv(df['close'], df['volume'])
        df['CMF'] = ta.cmf(df['high'], df['low'], df['close'], df['volume'], length=20)
        df['EOM'] = ta.eom(df['high'], df['low'], df['close'], df['volume'], length=14)

        # --- 5. CUSTOM FEATURES (Engenharia de Atributos) ---
        # Distância das Médias (Indica sobrecompra/sobrevenda)
        df['DIST_EMA_9'] = (df['close'] - df['EMA_9']) / df['EMA_9']
        df['DIST_SMA_200'] = (df['close'] - df['SMA_200']) / df['SMA_200']
        
        # Candle Patterns (Detecta doji, hammer, etc. via pandas_ta)
        df.ta.cdl_pattern(name="all", append=True)

        # Limpeza: remove valores iniciais vazios (NaN) gerados pelas médias
        return df.dropna()