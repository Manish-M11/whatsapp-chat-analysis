import streamlit as st
import preprocessor, helper
import matplotlib.pyplot as plt
import seaborn as sns

st.sidebar.title('Whatsapp-Chat-Analyzer')

uploaded_file = st.sidebar.file_uploader('Choose a file')

if uploaded_file is not None:
    bytes_data = uploaded_file.getvalue()
    data = bytes_data.decode('UTF-8')

    df = preprocessor.preprocess(data)

    # fetch unique users
    user_list = df['user'].unique().tolist()
    user_list.sort()
    user_list.insert(0, 'Overall')

    selected_user = st.sidebar.selectbox('Select analysis wrt', user_list)

    if st.sidebar.button('Analyze'):
        num_messages, words, num_media_message, num_deleted_message = helper.fetch_stats(selected_user, df)
        st.title('Top statistics')
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.header('Total Message')
            st.title(num_messages)

        with col2:
            st.header('Total Words')
            st.title(words)

        with col3:
            st.header('Total Media Message')
            st.title(num_media_message)
        with col4:
            st.header('Total deleted Message')
            st.title(num_deleted_message)

        # timelines
        st.title("Monthly timeline")
        mn_timeline = helper.monthly_timeline(selected_user, df)
        fig, ax = plt.subplots()
        ax.plot(mn_timeline['time'], mn_timeline['message'], color='green')
        plt.xticks(rotation='vertical')
        st.pyplot(fig)

        # activity map
        st.title('Activity map')
        col1, col2 = st.columns(2)

        with col1:
            st.title('Most busy day')
            busy_day = helper.most_active_weekday(selected_user, df)
            fig,ax = plt.subplots()
            ax.bar(busy_day.index, busy_day.values, color='green')
            plt.xticks(rotation='vertical')
            st.pyplot(fig)
        with col2:
            st.title('Most busy month')
            busy_month = helper.most_active_month(selected_user, df)
            fig,ax = plt.subplots()
            ax.bar(busy_month.index, busy_month.values, color='orange')
            plt.xticks(rotation='vertical')
            st.pyplot(fig)

        st.title("User heatmap")
        active_period = helper.most_active_time(selected_user, df)
        fig,ax = plt.subplots()
        ax = sns.heatmap(active_period)
        plt.xticks(rotation='vertical')
        st.pyplot(fig)

        if selected_user == 'Overall':
            st.title("Most busy users")
            x, percent_df = helper.most_busy_users(df)
            fig, ax = plt.subplots()

            col1, col2 = st.columns(2)
            with col1:
                ax.bar(x.index, x.values, align='center')
                plt.xticks(rotation='vertical')
                st.pyplot(fig)

            with col2:
                st.title('Most busy users by percentage')
                st.dataframe(percent_df)

    #WordCloud
    st.title('Most used words cloud')
    df_wc = helper.df_word_cloud(selected_user, df)
    fig,ax = plt.subplots()
    ax.imshow(df_wc)
    st.pyplot(fig)

    # Word Counter
    st.title('Most used words count')
    most_common_df = helper.most_common_words(selected_user, df)
    st.dataframe(most_common_df)

    # Emoji counter
    emoji_df = helper.emoji_helper(selected_user, df)
    st.title('Emoji Analysis')

    col1, col2 = st.columns(2)
    with col1:
        st.dataframe(emoji_df)
    with col2:
        fig, ax = plt.subplots()
        ax.pie(emoji_df['count'].head(10), labels=emoji_df['emoji'].head(10), autopct='%.2f')
        st.pyplot(fig)
