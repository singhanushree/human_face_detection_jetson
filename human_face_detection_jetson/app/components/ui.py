from streamlit import st

def display_header():
    st.title("Human Face Detection")
    st.subheader("Real-time Face Detection using NVIDIA Jetson Orin")
    st.write("This application detects human faces in real-time using various detection models.")

def display_model_selection(models):
    selected_model = st.selectbox("Select Face Detection Model", models)
    return selected_model

def display_detection_results(results):
    if results:
        st.subheader("Detection Results")
        for result in results:
            st.image(result['image'], caption=f"Detected: {result['label']}", use_column_width=True)
            st.write(f"Confidence: {result['confidence']:.2f}")

def display_metrics(cpu_usage, memory_usage):
    st.subheader("System Metrics")
    st.write(f"CPU Usage: {cpu_usage}%")
    st.write(f"Memory Usage: {memory_usage} MB")