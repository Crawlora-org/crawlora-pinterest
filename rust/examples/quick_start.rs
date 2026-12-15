use crawlora_pinterest::{Client, ModelPinterestSearchResponseDoc, PinterestSearchParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .pinterest
        .search(PinterestSearchParams {
            query: Some("interior design".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelPinterestSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
