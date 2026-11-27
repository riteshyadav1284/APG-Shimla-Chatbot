import streamlit as st

 # api key #



st.title("🤖 AI College Chatbot - Ritesh Kumar")
st.write("Mujhse college ke baare me kuch bhi pucho - Fees, Admission, Hostel")

# Get question from user
question = st.text_input("Ask your question:")

if question:
    question = question.lower()
if "fees" in question or "fee" in question or "kitni" in question:
        st.write("*AI:* B.Tech - 4 se 6.24 Lakh total, BCA / BBA - 2.8 Lakh total, MBA - 3 Lakh total, MCA - 77,000 per year, B.Pharm - 4.2 Lakh total hai.")
    
elif "course" in question or "branch" in question or "kya kya" in question:
        st.write("*AI:* APG me B.Tech (CSE, AI, Data Science), BCA, BBA, MBA, MCA, B.Pharm, LLB, BA LLB, B.Sc, BHM, BPT, M.Tech, M.Sc hai. Total 65+ courses hai.")
    
elif "admission" in question or "kab" in question or "apply" in question:
        st.write("*AI:* Admission merit pe hota hai. 12th me 45-50 % chahiye. B.Tech ke liye JEE Main chahiye. Online form agu.edu.in pe bhara jayega. Application fees 1000 Rs hai.")
    
elif "hostel" in question:
        st.write("*AI:* Haan Hostel hai, Boys aur Girls ke liye alag. Fees 85,000 se 95,000 per year hai. 3 Sharing aur 4 Sharing room hai, khana + WiFi included hai.")
    
elif "placement" in question or "job" in question or "package" in question:
        st.write("*AI:* Average package 3.5 - 4.5 LPA hai, Highest 10-12 LPA gaya hai. Company aati hai - Infosys, Wipro, HCL, TCS, Deloitte, IBM.")
    
elif "location" in question or "kaha" in question or "address" in question:
        st.write("*AI:* APG Shimla University, Shoghi-Mehli Bypass Road, Near Panthaghati, Shimla, Himachal Pradesh me hai.")
    
elif "timing" in question or "time" in question:
        st.write("*AI:* College subah 9 baje se 4 baje tak hai. Library 9 se 6 baje tak khulti hai.")
    
elif "library" in question or "book" in question:
        st.write("*AI:* Haan, Library me 10,000+ books hai, Computer Lab aur Research Lab bhi hai.")
    
elif "sports" in question or "khel" in question:
        st.write("*AI:* Haan, Cricket Ground, Football, Badminton, aur har saal Sports Day aur Fest hota hai.")
    
elif "scholarship" in question or "discount" in question:
        st.write("*AI:* Haan, APGST Scholarship Test hota hai. 12th me 90% walo ko 75% tak scholarship milti hai. Merit-cum-means scholarship bhi hai.")
    
elif "established" in question or "kab bana" in question or "ugc" in question:
        st.write("*AI:* APG Shimla University 2012 me bani thi. Ye UGC se recognized Private University hai.")
    
elif "contact" in question or "number" in question or "email" in question:
        st.write("*AI:* Contact - 0177-2006000, Email - admissions@apg.edu.in, Website - www.agu.edu.in")
    
elif "hello" in question or "hi" in question or "hey" in question:
        st.write("*AI:* Hello! Main APG Shimla University ka Chatbot hu. Fees, Course, Hostel, Placement ke baare me pucho.")
    
else:
        st.write("*AI:* Ye detail abhi add nahi hai. Fees, Course, Admission, Hostel, Placement, Scholarship me se kuch pucho.")


st.write("---")
st.write("Made by Ritesh Kumar| Python + Chatbot Logic")