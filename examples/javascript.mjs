import { PinterestClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new PinterestClient({ apiKey });

  const search = await client.search({ query: "interior design" });
  console.log("search", search);
  const categories = await client.categories({  });
  console.log("categories", categories);
