import { useCallback, useState } from "react";

import { sendAssistantMessage } from "../services/assistantService";
import {
  startVoiceRecording,
  stopVoiceRecording,
} from "../services/audioService";

import type { Message } from "../types/assistant";

export function useAssistant() {
  const [message, setMessage] = useState("");

  const [messages, setMessages] = useState<Message[]>([
    {
      id: 1,
      role: "mona",
      text: "Hello! I'm MONA. My assistant systems are ready. How can I help you?",
    },
  ]);

  const [isLoading, setIsLoading] = useState(false);
  const [isRecording, setIsRecording] = useState(false);

  const sendMessage = useCallback(async () => {
    const trimmed = message.trim();

    if (!trimmed || isLoading || isRecording) return;

    setMessages((current) => [
      ...current,
      {
        id: Date.now(),
        role: "user",
        text: trimmed,
      },
    ]);

    setMessage("");
    setIsLoading(true);

    try {
      const result = await sendAssistantMessage(trimmed);

      setMessages((current) => [
        ...current,
        {
          id: Date.now(),
          role: "mona",
          text: result.response.message,
        },
      ]);
    } catch (error) {
      setMessages((current) => [
        ...current,
        {
          id: Date.now(),
          role: "mona",
          text:
            error instanceof Error
              ? `I couldn't process your request. ${error.message}`
              : "I couldn't connect to my assistant systems.",
        },
      ]);
    } finally {
      setIsLoading(false);
    }
  }, [message, isLoading, isRecording]);

  const startRecording = useCallback(async () => {
    if (isLoading || isRecording) return;

    setIsLoading(true);

    try {
      await startVoiceRecording();
      setIsRecording(true);
    } catch (error) {
      setMessages((current) => [
        ...current,
        {
          id: Date.now(),
          role: "mona",
          text:
            error instanceof Error
              ? `Unable to start recording. ${error.message}`
              : "Unable to start microphone recording.",
        },
      ]);
    } finally {
      setIsLoading(false);
    }
  }, [isLoading, isRecording]);

  const stopRecording = useCallback(async () => {
    if (!isRecording || isLoading) return;

    setIsLoading(true);

    try {
      const result = await stopVoiceRecording();

      const transcription = result.data.transcription;
      const assistantResponse = result.data.assistant.response.message;

      setMessages((current) => [
        ...current,
        {
          id: Date.now(),
          role: "user",
          text: transcription || "Voice input received.",
        },
        {
          id: Date.now() + 1,
          role: "mona",
          text: assistantResponse,
        },
      ]);
    } catch (error) {
      setMessages((current) => [
        ...current,
        {
          id: Date.now(),
          role: "mona",
          text:
            error instanceof Error
              ? `Unable to process your voice input. ${error.message}`
              : "Something went wrong while processing your recording.",
        },
      ]);
    } finally {
      setIsRecording(false);
      setIsLoading(false);
    }
  }, [isRecording, isLoading]);

  const toggleRecording = useCallback(async () => {
    if (isRecording) {
      await stopRecording();
    } else {
      await startRecording();
    }
  }, [isRecording, startRecording, stopRecording]);

  return {
    message,
    setMessage,
    messages,
    isLoading,
    isRecording,
    sendMessage,
    toggleRecording,
  };
}