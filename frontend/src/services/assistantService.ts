import { apiRequest } from "./api";
import type { AssistantCommandResponse } from "../types/assistant";

export async function sendAssistantMessage(
  command: string
): Promise<AssistantCommandResponse> {
  return apiRequest<AssistantCommandResponse>(
    "/api/assistant/command",
    {
      method: "POST",
      body: JSON.stringify({ command }),
    }
  );
}
