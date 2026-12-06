#!/usr/bin/env python
# coding: utf-8

# In[3]:


import numpy as np
import tensorflow as tf
from tensorflow.keras.layers import Dense
from tensorflow.keras.models import Sequential
from  tensorflow.keras.optimizers import Adam


# In[75]:


model=Sequential([
    Dense(units=10,activation='relu',input_shape=(10,)),
    Dense(units=8,activation='relu'),
    Dense(units=5,activation='relu'),
    Dense(units=3,activation='linear'),
    Dense(units=1,activation='sigmoid'),
])#指定模型类型和神经网络结构
from tensorflow.keras.losses import BinaryCrossentropy#用于设置学习率


# In[76]:


import numpy as np

rng = np.random.default_rng(420)      # 改这个种子就换一套数据
N_FEATURES, N_TRAIN, N_PRED = 10, 800, 200

def make_data(n):
    X = rng.normal(0.0, 1.0, size=(n, N_FEATURES))          # 10 个特征
    w = rng.uniform(-1.0, 1.0, size=N_FEATURES)
    w /= np.linalg.norm(w)
    logits = 1.8 * (X @ w) + rng.normal(0.0, 0.6, size=n)    # 带噪声的线性边界
    p = 1.0 / (1.0 + np.exp(-logits))
    y = (rng.random(n) < p).astype(np.int32)                 # 按概率抽 0/1
    return X, y

X, Y = make_data(N_TRAIN)          # 训练集 (800,10) / (800,)
X_pred, Y_pred = make_data(N_PRED) # 预测集 (200,10) / (200,)


# In[77]:


opt=Adam(learning_rate=0.001)#Adam算法优化学习率
model.compile(optimizer=opt,loss=BinaryCrossentropy())#指定损失函数（二元交叉熵损失函数 其中二元是指输出结果只能为0或1）
history=model.fit(X,Y,epochs=100,shuffle=True)#训练模型
import matplotlib.pyplot as plt
plt.plot(history.history['loss'], label='train loss')
plt.xlabel('epoch'); plt.ylabel('loss'); plt.legend(); plt.show()


# In[78]:


X1=X[::3]
Y1=Y[::3]
y_hat = (model.predict(X1) > 0.5).astype(int)     # 预测集只喂 X_pred
print("预测集准确率:", (y_hat.ravel() == Y1).mean())


# In[79]:


X1=X[::2]
Y1=Y[::2]
y_hat = (model.predict(X1) > 0.5).astype(int)     # 预测集只喂 X_pred
print("预测集准确率:", (y_hat.ravel() == Y1).mean())


# In[80]:


X1=X[::]
Y1=Y[::]
y_hat = (model.predict(X1) > 0.5).astype(int)     # 预测集只喂 X_pred
print("预测集准确率:", (y_hat.ravel() == Y1).mean())


# In[ ]:




