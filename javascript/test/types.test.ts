import { PinterestClient } from "../src/index.js";

const client = new PinterestClient({ apiKey: "test-key" });
void client.board({"username": "sample", "slug": "sample"});
void client.request("pinterest-board", {"username": "sample", "slug": "sample"});
const streamResponse: Promise<Response> = client.request("pinterest-board", {"username": "sample", "slug": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("pinterest-board", {"username": "sample", "slug": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.board({"username": "sample", "slug": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("pinterest-board", {"username": "sample", "slug": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("pinterest-board", {"username": "sample", "slug": "sample"}, { responseType: "text" });
void rawText;


void client.categories();
void client.request("pinterest-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.board();
