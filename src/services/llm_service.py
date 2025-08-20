import base64
from langchain_community.chat_models import ChatOllama
from langchain_core.messages import HumanMessage

MODEL_NAME = "llava"

def get_music_description(image_bytes: bytes) -> str:
    """
    Gets a music description from an image using a multimodal LLM with LangChain.

    Args:
        image_bytes: The bytes of the image.

    Returns:
        A string describing the music evoked by the image.
    """
    encoded_image = base64.b64encode(image_bytes).decode("utf-8")

    try:
        chat = ChatOllama(model=MODEL_NAME)

        message = HumanMessage(
            content=[
                {
                    "type": "text",
                    "text": "Describe the type of music that this image evokes. For example, a serene beach might evoke calm, acoustic music. A bustling city scene might evoke energetic electronic music. Be descriptive.",
                },
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{encoded_image}"}},
            ]
        )

        response = chat.invoke([message])
        return response.content.strip()

    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return "An unexpected error occurred."