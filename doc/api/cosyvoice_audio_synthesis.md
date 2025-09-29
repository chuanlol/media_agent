CosyVoice speech synthesis Python SDK
Updated at: 2025-08-21 14:08
Product
Community
This topic describes the parameters and interface details of the CosyVoice speech synthesis Python SDK.

Important
This document applies only to the China (Beijing) region. To use the model, you must use an API key from the China (Beijing) region.

User guide: For model introductions and selection recommendations, see Speech synthesis - CosyVoice.

Prerequisites
You have activated Alibaba Cloud Model Studio and obtained an API key. Configure the API key as an environment variable instead of hard coding it in your code to prevent security risks that can result from code exposure.

Note
When you need to provide temporary access permissions to third-party applications or users, or want to strictly control high-risk operations such as accessing or deleting sensitive data, we recommend that you use temporary authentication tokens.

Compared with long-term API keys, temporary authentication tokens provide higher security. They have shorter validity periods of 60 seconds, which makes them suitable for temporary call scenarios and effectively reduces the risk of API key leakage.

Usage: In your code, replace the API key with the temporary authentication token to perform authentication.

Install the latest version of the DashScope SDK.

Text and format limitations for speech synthesis
Text length limits
Non-streaming calls (Synchronous call or Asynchronous call): The text length in a single request cannot exceed 2,000 characters.

Streaming calls: The text length in a single request cannot exceed 2,000 characters, and the total text length cannot exceed 200,000 characters.

Character calculation rules
Chinese character: 2 characters

English letter, number, punctuation mark, or space: 1 character

The content of SSML tags is included when calculating the text length.

Examples:

"你好" → 2 + 2 = 4 characters

"中A文123" → 2 + 1 + 2 + 1 + 1 + 1 = 8 characters

"中文。" → 2 + 2 + 1 = 5 characters

"中 文。" → 2 + 1 + 2 + 1 = 6 characters

"<speak>你好<speak/>" → 7 + 2 + 2 + 8 = 19 characters

Encoding format
Use UTF-8 encoding.

Support for mathematical expressions
The mathematical expression parsing feature is currently available only for the cosyvoice-v2 model. It supports common mathematical expressions found in primary and secondary school, including but not limited to basic arithmetic, algebra, and geometry.

For more information, see Support for Latex (Chinese language only).

SSML support
The Speech Synthesis Markup Language (SSML) feature is currently available only for some voices of the cosyvoice-v2 model. You can check the voice list to confirm SSML support. The following conditions must be met:

You must use DashScope SDK 1.23.4 or a later version.

Only synchronous call and asynchronous call (that is, the call method of the SpeechSynthesizer class) are supported. Streaming call (that is, the streaming_call method of the SpeechSynthesizer class) are not supported.

The usage is the same as for standard speech synthesis. You can pass the text containing SSML to the call method of the SpeechSynthesizer class.

Get started
The SpeechSynthesizer class provides key interfaces for speech synthesis and supports the following call methods:

Synchronous call: After you submit text, the server processes it immediately and returns the complete synthesized audio. This process is blocking, which means the client must wait for the server to finish before proceeding. This method is suitable for short text synthesis.

Asynchronous call: You can send the entire text to the server in one go and receive the synthesized audio in real time. Sending text in segments is not allowed. This method is suitable for short text synthesis scenarios that require low latency.

Streaming call: You can send text to the server incrementally and receive the synthesized audio in real time. You can send long text in segments, and the server begins processing as soon as it receives a portion of the text. This method is suitable for long text synthesis scenarios that require low latency.

Synchronous call
You can submit a single speech synthesis task and obtain the full result at once without using a callback function. No intermediate results are streamed.

image
You can instantiate the SpeechSynthesizer class, bind the request parameters, and call the call method to synthesize the audio and obtain the binary data.

The length of the sent text cannot exceed 2,000 characters. For more information, see the call method of the SpeechSynthesizer class.

Important
You must re-initialize the SpeechSynthesizer instance before each call to the call method.

Click to view the full example

Asynchronous call
You can submit a single speech synthesis task and stream the intermediate results through a callback. The synthesized result is obtained through the callback functions in ResultCallback.

image
You can instantiate the SpeechSynthesizer class, bind the request parameters and the ResultCallback interface, call the call method to start synthesis, and receive the result in real time through the on_data method of the ResultCallback interface.

The length of the sent text cannot exceed 2,000 characters. For more information, see the call method of the SpeechSynthesizer class.

Important
You must re-initialize the SpeechSynthesizer instance before each call to the call method.

Click to view the full example

Streaming calls
You can submit text multiple times within a single speech synthesis task and receive the synthesized result in real time through a callback.

Note
For streaming input, you can call streaming_call multiple times to submit text fragments in sequence. The server automatically segments sentences after receiving the fragments:

Complete sentences are synthesized immediately.

Incomplete sentences are buffered until they are complete, then synthesized.

When you call streaming_complete, the server forcibly synthesizes all received but unprocessed text fragments, including incomplete sentences.

The interval between sending text fragments cannot exceed 23 seconds, or a "request timeout after 23 seconds" exception is triggered.

If there is no more text to send, you can call streaming_complete promptly to end the task.

The server enforces a 23-second timeout mechanism that cannot be modified by the client.
image
Instantiate the SpeechSynthesizer class.

Instantiate the SpeechSynthesizer class and bind the request parameters and the ResultCallback interface.

Stream the text.

Stream the text by calling the streaming_call method of the SpeechSynthesizer class multiple times to send the text to be synthesized to the server in segments.

While you send the text, the server returns the synthesized result to the client in real time through the on_data method of the ResultCallback interface.

The length of the text fragment sent in each call to the streaming_call method (the text parameter) cannot exceed 2,000 characters, and the total length of all text sent cannot exceed 200,000 characters.

You can end the process.

End the process by calling the streaming_complete method of the SpeechSynthesizer class to end the speech synthesis.

This method blocks the current thread until the on_complete or on_error callback of the ResultCallback interface is triggered. After the callback is triggered, the thread is unblocked.

Make sure to call this method. Otherwise, the final part of the text may not be converted to speech.

Click to view the full example

Request parameters
You can set the request parameters through the constructor of the SpeechSynthesizer class.






Parameter

Type

Default

Required

Description

model

str

-

Yes

Specifies the model. Supported values are cosyvoice-v2.

voice

str

-

Yes

Specifies the voice to use for speech synthesis.

The following two types of voices are supported:

Default voices. For more information, see Voice list.

A custom voice that is created using the voice cloning feature. When you use a cloned voice (ensure that the voice cloning and speech synthesis services are under the same account), you must set the voice parameter to the ID of the voice. For the complete procedure, see Sample code: Use cloned voice for speech synthesis.

format

enum

Varies by voice

No

Specifies the audio coding format and sample rate.

If you do not specify the format, the synthesized audio has a sample rate of 22.05 kHz and is in MP3 format.

Note
The default sample rate is the optimal sample rate for the current voice. If this parameter is not set, the output uses this sample rate by default. Downsampling and upsampling are also supported.

The following audio coding formats and sample rates are supported:

Audio coding formats and sample rates supported by both cosyvoice-v2 and cosyvoice-v1:

AudioFormat.WAV_8000HZ_MONO_16BIT: WAV format, 8 kHz sample rate

AudioFormat.WAV_16000HZ_MONO_16BIT: WAV format, 16 kHz sample rate

AudioFormat.WAV_22050HZ_MONO_16BIT: WAV format, 22.05 kHz sample rate

AudioFormat.WAV_24000HZ_MONO_16BIT: WAV format, 24 kHz sample rate

AudioFormat.WAV_44100HZ_MONO_16BIT: WAV format, 44.1 kHz sample rate

AudioFormat.WAV_48000HZ_MONO_16BIT: WAV format, 48 kHz sample rate

AudioFormat.MP3_8000HZ_MONO_128KBPS: MP3 format, 8 kHz sample rate

AudioFormat.MP3_16000HZ_MONO_128KBPS: MP3 format, 16 kHz sample rate

AudioFormat.MP3_22050HZ_MONO_256KBPS: MP3 format, 22.05 kHz sample rate

AudioFormat.MP3_24000HZ_MONO_256KBPS: MP3 format, 24 kHz sample rate

AudioFormat.MP3_44100HZ_MONO_256KBPS: MP3 format, 44.1 kHz sample rate

AudioFormat.MP3_48000HZ_MONO_256KBPS: MP3 format, 48 kHz sample rate

AudioFormat.PCM_8000HZ_MONO_16BIT: PCM format, 8 kHz sample rate

AudioFormat.PCM_16000HZ_MONO_16BIT: PCM format, 16 kHz sample rate

AudioFormat.PCM_22050HZ_MONO_16BIT: PCM format, 22.05 kHz sample rate

AudioFormat.PCM_24000HZ_MONO_16BIT: PCM format, 24 kHz sample rate

AudioFormat.PCM_44100HZ_MONO_16BIT: PCM format, 44.1 kHz sample rate

AudioFormat.PCM_48000HZ_MONO_16BIT: PCM format, 48 kHz sample rate

Audio coding formats and sample rates supported only by cosyvoice-v2:

If the audio format is Opus, you can adjust the bitrate using the bit_rate parameter. This is applicable only to DashScope SDK 1.24.0 and later versions.

AudioFormat.OGG_OPUS_8KHZ_MONO_32KBPS: Opus format, 8 kHz sample rate, 32 kbps bitrate

AudioFormat.OGG_OPUS_16KHZ_MONO_16KBPS: Opus format, 16 kHz sample rate, 16 kbps bitrate

AudioFormat.OGG_OPUS_16KHZ_MONO_32KBPS: Opus format, 16 kHz sample rate, 32 kbps bitrate

AudioFormat.OGG_OPUS_16KHZ_MONO_64KBPS: Opus format, 16 kHz sample rate, 64 kbps bitrate

AudioFormat.OGG_OPUS_24KHZ_MONO_16KBPS: Opus format, 24 kHz sample rate, 16 kbps bitrate

AudioFormat.OGG_OPUS_24KHZ_MONO_32KBPS: Opus format, 24 kHz sample rate, 32 kbps bitrate

AudioFormat.OGG_OPUS_24KHZ_MONO_64KBPS: Opus format, 24 kHz sample rate, 64 kbps bitrate

AudioFormat.OGG_OPUS_48KHZ_MONO_16KBPS: Opus format, 48 kHz sample rate, 16 kbps bitrate

AudioFormat.OGG_OPUS_48KHZ_MONO_32KBPS: Opus format, 48 kHz sample rate, 32 kbps bitrate

AudioFormat.OGG_OPUS_48KHZ_MONO_64KBPS: Opus format, 48 kHz sample rate, 64 kbps bitrate

volume

int

50

No

The volume of the synthesized audio. Valid values: 0 to 100.

Important
This field differs in various versions of the DashScope SDK:

SDK versions 1.20.10 and later: volume

SDK versions earlier than 1.20.10: volumn

speech_rate

float

1.0

No

The speech rate of the synthesized audio. Valid values: 0.5 to 2.

0.5: 0.5 times the default speech rate.

1: The default speech rate. This is the default output rate of the model, which may vary slightly depending on the voice. The rate is approximately four characters per second.

2: 2 times the default speech rate.

pitch_rate

float

1.0

No

The pitch of the synthesized audio. Valid values: 0.5 to 2.

bit_rate

int

32

No

Specifies the audio bitrate. Valid values: 6 to 510 kbps.

A higher bitrate results in better audio quality and a larger file size.

This parameter is available only when the model is cosyvoice-v2 and the audio format is Opus.

Note
Set the bit_rate parameter through the additional_params parameter:

 
synthesizer = SpeechSynthesizer(model="cosyvoice-v2",
                                voice="longxiaochun_v2",
                                format=AudioFormat.OGG_OPUS_16KHZ_MONO_16KBPS,
                                additional_params={"bit_rate": 32})
callback

ResultCallback

-

No

Callback interface (ResultCallback).

Key interfaces
The SpeechSynthesizer class
SpeechSynthesizer is imported through from dashscope.audio.tts_v2 import * and provides key interfaces for speech synthesis.





Method

Parameters

Return value

Description

 
def call(self, text: str, timeout_millis=None)
text: The text to be synthesized.

timeout_millis: The timeout period for blocking the thread, in milliseconds. If this parameter is not set or is set to 0, it does not take effect.

Returns binary audio data if ResultCallback is not specified. Otherwise, returns None.

Converts a whole piece of text (either plain text or text with SSML) into speech.

When you create a SpeechSynthesizer instance, two cases exist:

ResultCallback is not specified: The call method blocks the current thread until speech synthesis is complete and returns the binary audio data. For usage, see Synchronous call.

ResultCallback is specified: The call method immediately returns None and returns the speech synthesis result through the on_data method of the ResultCallback interface. For usage, see Asynchronous call.

Important
You must re-initialize the SpeechSynthesizer instance before each call to the call method.

 
def streaming_call(self, text: str)
text: The text fragment to be synthesized.

None

Streams the text to be synthesized. Text with SSML is not supported.

You can call this interface multiple times to send the text to be synthesized to the server in multiple parts. The synthesis result is obtained through the on_data method of the ResultCallback interface.

For usage, see Streaming calls.

 
def streaming_complete(self, complete_timeout_millis=600000)
complete_timeout_millis: The waiting time, in milliseconds.

None

Ends the streaming speech synthesis.

This method blocks the current thread for N milliseconds, where N is determined by complete_timeout_millis, until the task is complete. If completeTimeoutMillis is set to 0, it waits indefinitely.

By default, if the waiting time exceeds 10 minutes, the waiting stops.

For usage, see Streaming calls.

Important
For streaming calls, make sure to call this method. Otherwise, parts of the synthesized speech may be missing.

 
def get_last_request_id(self)
None

The request_id of the last task.

Gets the request_id of the last task.

 
def get_first_package_delay(self)
None

First package delay

Gets the first package delay, which is typically around 500 ms.

The first package delay is the time between when the text is sent and when the first audio packet is received, measured in milliseconds. Use this method after the task is complete.

 
def get_response(self)
None

The last message

Gets the last message, which is in JSON format. You can use this to get task-failed errors.

Callback interface (ResultCallback)
For asynchronous or streaming calls, the server uses callbacks to return key process information and data to the client. You need to implement the callback methods to handle the information or data returned by the server.

You can import it using from dashscope.audio.tts_v2 import *.

Click to view an example





Method

Parameters

Return value

Description

 
def on_open(self) -> None
None

None

This method is called immediately after a connection is established with the server.

 
def on_event( self, message: str) -> None
message: The information returned by the server.

None

This method is called when there is a response from the service. The message is a JSON string that you can parse to get the Request ID.

 
def on_complete(self) -> None
None

None

This method is called after all synthesized data has been returned (speech synthesis is complete).

 
def on_error(self, message) -> None
message: The exception information.

None

This method is called when an exception occurs.

 
def on_data(self, data: bytes) -> None
data: The binary audio data returned by the server.

None

This method is called when the server returns synthesized audio.

You can combine the binary audio data into a complete audio file and play it with a player, or play it in real time with a player that supports streaming playback.

Important
In streaming speech synthesis, for compressed formats such as mp3 and opus, the audio segments must be played using a streaming player. Do not play them frame by frame to avoid decoding failures.

Players that support streaming playback include ffmpeg, pyaudio (Python), AudioFormat (Java), and MediaSource (Javascript).
When combining audio data into a complete audio file, write to the same file in append mode.

For wav and mp3 formats in streaming speech synthesis, only the first frame contains header information. Subsequent frames contain only audio data.

 
def on_close(self) -> None
None

None

This method is called after the service has closed the connection.

Response
The server returns binary audio data:

Synchronous call: You can process the binary audio data returned by the call method of the SpeechSynthesizer class.

Asynchronous call or streaming call: You can process the parameter (bytes type data) of the on_data method of the ResultCallback interface.