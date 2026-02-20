import streamlit as st
def main():
    st.title("What My Little Pony Character Are You? 🦄")
    st.write("Answer these questions to discover your inner pony!")
    st.image("images/MLP.MAIN.JPG")
    q1=st.radio(
        "What element of harmony is your favorite?",
        ['Honesty','Kindness','Laughter','Generosity','Loyalty','Magic']
        #NEW
        )
    q2=st.multiselect(
        'Pick a hobbies',
        ["Baking","Reading","Taking care of animals","Sports","Rodeo"]
        #NEW
        )
    q3=st.selectbox(
        "What is your favorite color?",
        ['Purple','White','Yellow','Pink','Orange','Blue']
        #New
        )
    q4=st.radio(
        "What's your dream pet?",
        ['Bunny','Dragon','Cat','Alligator']
        )
  
    q5=st.selectbox(
        "Are you inroverted or extroverted",
        ['Introverted','Extroverted']
   
        )

    #Scoring
    group1=0 #Twilight/AppleJack/Rarity
    group2=0 #Rainbow/Fluttershy/Pinkie

    #Add point
    if q1 in ['Magic','Honesty','Generosity']:
        group1+=3
    else:
        group2+=3

    for hobbies in q2:
        if hobbies in['Reading','Sewing','Rodeo']:
            group1+=2
        else:
            group2+=2
    #Show result
    if st.button('Reveal my results!'):
        if group1>group2:
            st.write('You are...')
            st.image("images/twilight.png")
            st.image("images/rarity.png")
            st.image("images/apple.png")
        else:
            st.write('You are..')
            st.image("images/rainbow.WEBP")
            st.image("images/flutter.png")
            st.image("images/Pinkie-Pie-Download-PNG-Image.png",width=300)
main()
        


