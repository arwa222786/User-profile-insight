{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "db45bcbc-eb3e-4f03-b7ac-c0ceab2b0c97",
   "metadata": {},
   "source": [
    "#User Profile Insights using Random User API"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "ddcf708c-8dbe-4a86-a5aa-11d10565849e",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "2026-04-20 14:39:07.104 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:07.105 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:07.106 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:07.107 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:07.109 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:07.110 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:07.110 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:07.111 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:07.111 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:07.112 No runtime found, using MemoryCacheStorageManager\n",
      "2026-04-20 14:39:07.115 No runtime found, using MemoryCacheStorageManager\n",
      "2026-04-20 14:39:07.118 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:07.119 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:07.121 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:07.122 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:07.623 Thread 'Thread-3': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:07.631 Thread 'Thread-3': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:07.632 Thread 'Thread-3': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.728 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.729 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.729 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.730 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.732 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.732 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.735 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.736 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.736 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.737 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.737 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.738 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.739 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.739 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.740 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.740 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.741 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.742 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.742 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.743 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.743 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.745 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.745 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.746 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.748 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.748 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.748 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.759 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.760 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.760 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.761 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.761 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.762 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.781 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.781 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-20 14:39:22.782 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n"
     ]
    },
    {
     "data": {
      "text/plain": [
       "DeltaGenerator()"
      ]
     },
     "execution_count": 3,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "import requests\n",
    "import pandas as pd\n",
    "import streamlit as st\n",
    "\n",
    "st.title(\"📊 User Data Dashboard\")\n",
    "\n",
    "# ---------------------------\n",
    "# 🔄 زر تحديث البيانات\n",
    "# ---------------------------\n",
    "if st.button(\"🔄 Refresh Data\"):\n",
    "    st.cache_data.clear()\n",
    "\n",
    "# ---------------------------\n",
    "# 📥 جلب البيانات (مع cache)\n",
    "# ---------------------------\n",
    "@st.cache_data\n",
    "def load_data():\n",
    "    url = 'https://randomuser.me/api/?results=50'\n",
    "    response = requests.get(url)\n",
    "\n",
    "    if response.status_code == 200:\n",
    "        data = response.json()\n",
    "        users = data['results']\n",
    "\n",
    "        df = pd.json_normalize(users)\n",
    "\n",
    "        df = df[['name.first', 'name.last', 'gender', 'dob.age', 'location.country', 'email']]\n",
    "        df.columns = ['First Name','Last Name','Gender','Age','Country','Email']\n",
    "\n",
    "        return df\n",
    "    else:\n",
    "        return pd.DataFrame()\n",
    "\n",
    "df = load_data()\n",
    "countries = st.sidebar.multiselect(\n",
    "    \"Select Country\",\n",
    "    options=df['Country'].unique(),\n",
    "    default=df['Country'].unique()\n",
    ")\n",
    "\n",
    "# ---------------------------\n",
    "# 📋 عرض البيانات\n",
    "# ---------------------------\n",
    "st.subheader(\"📋 User Data\")\n",
    "st.dataframe(df)\n",
    "\n",
    "# ---------------------------\n",
    "# 👥 عدد المستخدمين\n",
    "# ---------------------------\n",
    "st.subheader(\"👥 Total Users\")\n",
    "st.write(len(df))\n",
    "\n",
    "# ---------------------------\n",
    "# 📊 التحليل الإحصائي\n",
    "# ---------------------------\n",
    "st.subheader(\"📊 Statistical Analysis\")\n",
    "\n",
    "# متوسط الأعمار\n",
    "avg_age = df['Age'].mean()\n",
    "st.write(f\"🔢 Average Age: {avg_age:.2f}\")\n",
    "\n",
    "# عدد الذكور والإناث\n",
    "gender_count = df['Gender'].value_counts()\n",
    "st.write(\"👨‍🦱👩 Gender Count:\")\n",
    "st.bar_chart(gender_count)\n",
    "\n",
    "# عدد المستخدمين حسب الدولة\n",
    "country_count = df['Country'].value_counts()\n",
    "st.write(\"🌍 Users by Country:\")\n",
    "st.bar_chart(country_count)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "f25777b2-7487-4e37-9a7a-c54941e0c564",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "fa8c6d66-34df-4d90-893e-60a73877423f",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "c43e0da3-3970-4994-a858-50117fc5318a",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "3cf64235-a3d8-4715-a917-f71a5d455d4d",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "fe02941b-ffb5-4640-8dbd-7a17ed678fc6",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "46c3c598-72c9-4c81-9824-a8c85fc29145",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "911fa15a-4703-49b5-8e7e-3017649ea6d0",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "0a875a8b-dd75-4666-b52a-3a891dfce0bf",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "8931dfb6-5238-4c7c-8da3-a95a6f8030c4",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "f13ad64f-4654-4e36-91df-f5dac538d1a6",
   "metadata": {},
   "outputs": [],
   "source": [
    "\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "39460a6d-2aa9-4e7a-8393-d064ec24b82b",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "737d52f1-b90d-404f-b4a6-113b8e99474f",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "1007ce10-c3e5-40bb-aa11-4051db8f8e1d",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "def25f0c-79ad-4e03-8179-63a907de3866",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "6547c743-2c84-4ca5-ac60-92ef9f861ece",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "f4169e86-b214-4c5a-927a-e245c36c1398",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "49f1432c-3c5b-483f-a0d3-ab27e16d0c12",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.9"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
