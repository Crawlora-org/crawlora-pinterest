import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class PinterestClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-pinterest-js/0.1.0" });
    this["board"] = (...args) => this.request("pinterest-board", ...args);
    this["categories"] = (...args) => this.request("pinterest-categories", ...args);
    this["idea"] = (...args) => this.request("pinterest-idea", ...args);
    this["pin"] = (...args) => this.request("pinterest-pin", ...args);
    this["search"] = (...args) => this.request("pinterest-search", ...args);
    this["user"] = (...args) => this.request("pinterest-user", ...args);
    this["userBoards"] = (...args) => this.request("pinterest-user-boards", ...args);
    this["userPins"] = (...args) => this.request("pinterest-user-pins", ...args);
  }
}

export { PinterestClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default PinterestClient;
