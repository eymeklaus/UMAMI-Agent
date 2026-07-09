# **UMAMI-Agent**
![bike](image/agent.png)

## Project Overview:
UMAMI is an AI-powered culinary assistant designed to make recipe recommendations more reliable and personalized. Unlike traditional AI chatbots that rely primarily on a language model, UMAMI grounds every response in a structured recipe database using a LangChain SQL Agent. The system integrates more than 50,000 recipes with allergen and ingredient substitution data, enabling users to search recipes naturally while receiving accurate recommendations, allergy-aware suggestions, nutritional information, and ingredient alternatives. The project demonstrates the complete data pipeline—from data collection and database design to AI integration, deployment, and visualization.

**Objective**: 
Develop an intelligent recipe assistant that recommendations by combining Large Language Models with a structured recipe database.

## 📁 Key Features

1. [🍽️ Recipe recommendations]
2. [⚠️ Allergen-aware suggestions]
3. [🔄 Ingredient substitutions]
4. [🥗 Nutrition information]
5. [🤖 Reliable AI responses powered by SQL]

## 📁 Content
 
1. [:computer: Data Collection](#data-collection)  
2. [:hammer_and_pick: Technologies Used](#technologies-used)  
3. [✨ Presentation](#presentation-link)  
4. [:white_check_mark: Citations](#citations) 

---
## :computer: Data Collection
The raw data consisted of three datasets: 
- The first dataset [recipes](https://zenodo.org/records/15169428) containing recipes, ingredients, instructions and nutritional information.
- The second dataset [allergenic foods](http://research.bmh.manchester.ac.uk/informall/allergenic-foods/) containing a list of food allergens.
- The second dataset [substitute ingredients](https://www.ndsu.edu/agriculture/extension/publications/ingredient-substitutions) containing a list of posible substitute ingredients.

---
## :hammer_and_pick: Technologies Used
| Data Engineering | AI |Deployment|Visualization|
|Python|GPT-4o-mini|Streamlit|Tableau|
|Pandas|LangChain SQL Agent|SQLite|
|SQLite|OpenAI API|GitHub|

---
## ✨ The Presentation can be found in the next link: 
https://docs.google.com/presentation/d/11b0Nvh9QrCCUVEf5R9tyLmSYHWPkwfuwgqhVl_tku8k/edit?slide=id.g3f0fa11d427_0_700#slide=id.g3f0fa11d427_0_700

---
## :white_check_mark: Citations:
Build a SQL agent, LangChain Docs
https://docs.langchain.com/oss/python/langchain/sql-agent

Advanced-RAG-Series
https://github.com/Farzad-R/Advanced-QA-and-RAG-Series

Allergenic Food Database, University of Manchester"
http://research.bmh.manchester.ac.uk/informall/allergenic-foods/

Ingredient Substitution 
https://www.ndsu.edu/agriculture/extension/publications/ingredient-substitutions