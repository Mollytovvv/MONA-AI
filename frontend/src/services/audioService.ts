import { apiRequest } from "./api";

export interface AudioStartResponse {
  success: boolean;
  data: unknown;
}

export interface AudioStopResponse {
  success: boolean;
  data: {
    transcription: string;
    language: string;
    language_probability: number;
    assistant: {
      success: boolean;
      input: {
        text: string;
        source: string;
      };
      response: {
        intent: string;
        message: string;
      };
      speech: {
        success: boolean;
        message: string;
      };
    };
  };
}

export async function startVoiceRecording(): Promise<AudioStartResponse> {
  return apiRequest<AudioStartResponse>("/api/audio/record/start", {
    method: "POST",
  });
}

export async function stopVoiceRecording(): Promise<AudioStopResponse> {
  return apiRequest<AudioStopResponse>("/api/audio/record/stop", {
    method: "POST",
  });
}