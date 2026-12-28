"""
Python Node docs
"""
from typing import Any


def get_participant_data() -> dict:
    """
    Returns the current [participant's data](../concepts/conversations/participant_data.md){:target="_blank"} as a dictionary.
    """


def set_participant_data(data: dict) -> None:
    """
    Updates the current [participant's data](../concepts/conversations/participant_data.md){:target="_blank"} with the provided dictionary.
    This will overwrite any existing data.
    """


def set_participant_data_key(key_name: str, data: any) -> None:
    """
    Updates the current [participant's data](../concepts/conversations/participant_data.md){:target="_blank"} with the provided value at the specified key.
    """

def append_to_participant_data_key(key_name: str, data: any) -> None:
    """
    Appends the provided value to the [participant's data](../concepts/conversations/participant_data.md){:target="_blank"} at the specified key.
    If the value at the key is not a list, it will be converted to a list containing the provided value.
    """

def increment_participant_data_key(key_name: str, data: any) -> None:
    """
    Increments the value at the [participant's data](../concepts/conversations/participant_data.md){:target="_blank"} key with the specified value
    """

def get_participant_schedules() -> list:
    """
    Returns all active scheduled messages for the participant in the current experiment session.
    """


def get_temp_state_key(key_name: str) -> str | None:
    """
    Returns the value of the temporary state key with the given name.
    If the key does not exist, it returns `None`.

    See also: [Temporary State](pipeline-building/python_node_state_and_attachments.md#temporary-state)
    """


def set_temp_state_key(key_name: str, data: Any) -> None:
    """
    Sets the value of the temporary state key with the given name to the provided data.
    This will override any existing data for the key.

    See also: [Temporary State](pipeline-building/python_node_state_and_attachments.md#temporary-state)
    """


def get_session_state_key(key_name: str) -> str | None:
    """
    Returns the value of the session state key with the given name.
    If the key does not exist, it returns `None`.

    See also: [Session State](pipeline-building/python_node_state_and_attachments.md#session-state)
    """


def set_session_state_key(key_name: str, data: Any) -> None:
    """
    Sets the value of the session state key with the given name to the provided data.
    This will override any existing data for the key.

    See also: [Session State](pipeline-building/python_node_state_and_attachments.md#session-state)
    """


def get_selected_route(router_node_name: str) -> str | None:
    """
    Returns the route selected by a specific router node with the given name.
    If the node does not exist or has no route defined, it returns `None`.
    """


def get_node_path(node_name: str) -> list | None:
    """
    Returns a list containing the sequence of nodes leading to the target node.
    If the node is not found in the pipeline path, returns a list containing
    only the specified node name.
    """


def get_all_routes() -> dict:
    """
    Returns a dictionary containing all routing decisions made in the pipeline up to the current node.
    The keys are the node names and the values are the route keywords chosen by each router node.

    Note that in parallel workflows only the most recent route for a particular node will be returned.
    """


def add_message_tag(tag_name: str):
    """Adds a tag to the output message. To add multiple tags, call this function multiple times.
    Tag names longer than 100 characters are cut to 100 characters when saved."""


def add_session_tag(tag_name: str):
    """Adds a tag to the chat session. To add multiple tags, call this function multiple times.
    Tag names longer than 100 characters are cut to 100 characters when saved."""


def get_node_output(node_name: str) -> Any:
    """Returns the output of the specified node if it has been executed.
    If the node has not been executed, it returns `None`.
    """


def abort_with_message(message, tag_name: str = None) -> None:
    """Calling this will terminate the pipeline execution. No further nodes will get executed in
    any branch of the pipeline graph.

    The message provided will be used to notify the user about the reason for the termination.
    If a tag name is provided, it will be used to tag the output message.

    ```python
    # Abort pipeline with custom message
    if safety_violation_detected:
        abort_with_message("Content policy violation detected")
    ```
    """


def require_node_outputs(*node_names):
    """This function is used to ensure that the specified nodes have been executed and their outputs
    are available in the pipeline's state. If any of the specified nodes have not been executed,
    the node will not execute and the pipeline will wait for the required nodes to complete.

    This should be called at the start of the main function.

    ```python
    def main(input, **kwargs):
        require_node_outputs("nodeA", "nodeB")
        return get_node_output("nodeA") + get_node_output("nodeB")
    ```
    """


def wait_for_next_input():
    """Advanced utility that will abort the current execution when not all inputs have been received.
    This is only useful in cases where the workflow has parallel branches which might result in the node being
    executed more than once.

    This is similar to `require_node_outputs` but useful where some node outputs may be optional.

    ```python
    def main(input, **kwargs):
        a = get_node_output("a")
        b = get_node_output("b")
        if not a and not b:
            wait_for_next_input()
        # do something with a or b
    ```
    """


def add_file_attachment(filename: str, content: bytes, content_type: str | None = None) -> None:
    """Attaches a file to the chat session.

    This function can be used to attach files (e.g. downloaded via the HTTP client) to the
    assistant's response message. The file will be available for the user to download.

    Delivery depends on the channel:

    - **Web / API**: the file is offered as a download link in the chat.
    - **Email channel**: the file is sent as a MIME attachment in the same threaded reply as the
      bot's text response. If the file exceeds the size limit or is a denylisted type, an inline
      download link is included in the email body instead.
    - **Other channels**: behaviour varies; unsupported channels may fall back to a download link.

    Args:
        filename: The name to give the attached file, including the file extension
        content: The raw bytes of the file content
        content_type: Optional MIME type of the file (e.g. `"application/pdf"`, `"image/png"`).
            If not provided, it will be inferred from the filename.

    Example:
        ```python
        def main(input, **kwargs):
            # Download a file from an API
            response = http.get("https://api.example.com/report.pdf", auth="my-api")

            if response["is_success"]:
                # Attach the file to the chat
                add_file_attachment(
                    filename="report.pdf",
                    content=response["response_bytes"]
                )
                return "I've attached the report for you."

            return "Failed to download the report."

        def main_explicit_mime(input, **kwargs):
            # When the filename alone doesn't reliably indicate the MIME type
            response = http.get("https://api.example.com/export", auth="my-api")

            if response["is_success"]:
                add_file_attachment(
                    filename="export",
                    content=response["response_bytes"],
                    content_type="application/pdf"
                )
                return "Export attached."

            return "Failed to retrieve export."
        ```

    See also: [HTTP Client - Downloading and Attaching Files](external-api-calls/http_client.md#downloading-and-attaching-files)
    """

def end_session() -> None:
    """Ends the current session"""
