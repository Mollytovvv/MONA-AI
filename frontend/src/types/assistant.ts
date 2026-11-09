export type MessageRole = "user" | "mona";

export interface Message {
  id: number;
  role: MessageRole;
  text: string;
}

export interface AssistantResponse {
  success: boolean;
  intent: string;
  message: string;
}

export interface AssistantCommandResponse {
  success: boolean;
  input: {
    text: string;
    source: string;
  };
  response: AssistantResponse;
  speech?: {
    success: boolean;
    message: string;
  };
}
