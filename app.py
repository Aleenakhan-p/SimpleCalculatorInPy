import gradio as gr

# Calculator function
def calculator(num1, num2, operation):
    if operation == "Add":
        return num1 + num2
    elif operation == "Subtract":
        return num1 - num2
    elif operation == "Multiply":
        return num1 * num2
    elif operation == "Divide":
        if num2 == 0:
            return "❌ Cannot divide by zero"
        return num1 / num2

# Gradio interface
with gr.Blocks() as demo:
    gr.Markdown("<h1 style='text-align: center;'>🧮 Simple Calculator</h1>")
    
    with gr.Row():
        num1 = gr.Number(label="Enter first number", value=0)
        num2 = gr.Number(label="Enter second number", value=0)
    
    operation = gr.Radio(["Add", "Subtract", "Multiply", "Divide"], label="Choose Operation", value="Add")
    
    result = gr.Textbox(label="Result")
    
    calc_btn = gr.Button("✨ Calculate")
    calc_btn.click(fn=calculator, inputs=[num1, num2, operation], outputs=result)
    
    gr.Markdown("<center>Made with ❤️ using Gradio</center>")

# Run app
if __name__ == "__main__":
    demo.launch()
