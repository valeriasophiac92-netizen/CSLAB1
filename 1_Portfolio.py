import streamlit as st
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))


import streamlit as st
import info
import pandas as pd
def main():
    #About Me
    def about_me_section():
        st.header("About Me")
        st.image(info.profile_picture,width=200)
        st.write(info.about_me)
        st.write('---')
    about_me_section()

    #Sidebar Links
    def links_sections():
        st.sidebar.header("Links")
        linkedin_link=f'<a href="{info.my_linkedin_url}"><img src="{info.linkedin_image_url}" alt="LinkedIn" width="75" height="75"></a>'
        st.sidebar.markdown(linkedin_link, unsafe_allow_html=True)
        st.sidebar.text("Checkout my work")
        githud_link=f'<a href="{info.my_github_url}"><img src="{info.github_image_url}" alt="Github" width="65" height="65"></a>'
        st.sidebar.markdown(githud_link,unsafe_allow_html=True)
        st.sidebar.text('Or email me!')
        email_html=f'<a href="mailto:{info.my_email_address}"><img src="{info.email_image_url}" alt="Email" width="75" height="75"></a>'
        st.sidebar.markdown(email_html,unsafe_allow_html=True)
    links_sections()
    #education
    def education_section(education_data,course_data):
        st.header("Education")
        st.subheader(f"{education_data['Institution']}")
        st.markdown(f"Degree:{education_data['Degree']}")
        st.markdown(f"Graduation Date:{education_data['Graduation Date']}")
        st.markdown(f"GPA:{education_data['GPA']}")
        st.write("**Relevant Coursework:**")
        coursework=pd.DataFrame(course_data)
        st.dataframe(coursework,column_config={
            "code":"Course Code",
            "names":"Course Names",
            "smester_taken": "Semester Taken",
            "skill": "What I Learned"},
            hide_index=True
                     )
        st.write("---")
                
    education_section(info.education_data,info.course_data)

    #Professional Experince

    def experience_section(experince_data):
        st.header("Professional Experince")
        for job_title,(job_description,image)in experince_data.items():
            expander=st.expander(f"{job_title}")
            expander.image(image,width=250)
            for bullet in job_description:
                expander.write(bullet)
            st.write("---")
    experience_section(info.experience_data)

    #projects

    def project_section(projects_data):
        st.header("Projects")
        for project_name,project_description in projects_data.items():
            expander=st.expander(f"{project_name}")
            expander.write(project_description)
        st.write("---")
    project_section(info.projects_data)

    #skills

    def skills_section(programming_data,spoken_data):
        st.header("Skills")
        st.subheader("Programming Languages")
        for skill,percentage in programming_data.items():
            st.write(f"{skill} {info.programming_icons.get(skill, '')}")
            st.progress(percentage)
        st.subheader('Spoken Language')
        for spoken,proficiency in spoken_data.items():
            st.write(f"- {spoken} {info.spoken_icons.get(spoken, '')} — {proficiency}")
    skills_section(info.programming_data,info.spoken_data)

    #Activities

    def activities_section(leadership_data,activity_data):
        st.header("Activities")
        tab1,tab2=st.tabs(["Leadership","Community Service"])
        with tab1:
            st.subheader("Leadership")
            for title,(details,image)in leadership_data.items():
                expander=st.expander(f"{title}")
                expander.image(image,width=250)
                for bullet in details:
                    expander.write(bullet)
        with tab2:
            st.subheader("Community Service")
            for title, details in activity_data.items():
                expander=st.expander(f'{title}')
                for bullet in details:
                                    expander.write(bullet)
        st.write("---")
    activities_section(info.leadership_data,info.activity_data)
main()
              
    
    


    
