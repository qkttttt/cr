#!/usr/bin/env python
# coding: utf-8

# In[2]:


import streamlit as st
import joblib
import pandas as pd
import os

# ---------------------- 基础配置 ----------------------
st.set_page_config(page_title="职业病诊断预测", layout="centered")
st.title("铬（Cr）暴露风险快速筛查系统")

# ---------------------- 加载模型 ----------------------
@st.cache_resource
def load_model():
    model_path = "cr_risk_model.pkl"
    if not os.path.exists(model_path):
        st.error("❌ 未找到模型文件 cr_risk_model.pkl！")
        st.stop()
    return joblib.load(model_path)

model = load_model()

# ---------------------- 选项定义 ----------------------
# 检查指标选项（0-4）
check_options = [f"{num} - {desc}" for num, desc in [(0,"无异常"),(1,"轻度异常"),(2,"中度异常"),(3,"重度异常"),(4,"未做检查/缺失值")]]
check_map = {opt: int(opt.split(" - ")[0]) for opt in check_options}
# 企业规模选项（1-4）
company_options = [f"{num} - {desc}" for num, desc in [(1,"大型"),(2,"中型"),(3,"小型"),(4,"微型")]]
company_map = {opt: int(opt.split(" - ")[0]) for opt in company_options}

# ---------------------- 5个题目 ----------------------
st.subheader("请填写/选择以下信息")

# 1. 接害年（非负整数）
q1 = st.number_input("1. 接害年（年）", min_value=0, value=0, step=1, key="q1")

# 2. 工龄（非负整数）
q2 = st.number_input("2. 工龄（年）", min_value=0, value=0, step=1, key="q2")

# 3. 白蛋白（异常状态）
q3 = st.radio("3. 白蛋白", options=check_options, key="q3", horizontal=True)
q3_val = check_map[q3]

# 4. 淋巴细胞计数（L）（异常状态）
q4 = st.radio("4. 淋巴细胞计数（L）", options=check_options, key="q4", horizontal=True)
q4_val = check_map[q4]

# 5. 用人单位企业规模
q5 = st.radio("5. 用人单位企业规模", options=company_options, key="q5", horizontal=True)
q5_val = company_map[q5]

# ---------------------- 预测结果 ----------------------
st.write("---")
if st.button("生成诊断结果", type="primary"):
    input_data = {
        "接害年": q1,
        "工龄": q2,
        "白蛋白": q3_val,
        "淋巴细胞计数（L）": q4_val,
        "用人单位企业规模": q5_val
    }
    pred_code = model.predict(pd.DataFrame([input_data]))[0] + 1
    result_map = {1:"目前未见异常",2:"复查",3:"疑似职业病",4:"职业禁忌症",5:"其他疾病或异常"}
    
    st.success(f"结论代码：{pred_code} → {result_map[pred_code]}")


# In[ ]:





# In[ ]:





# In[ ]:




