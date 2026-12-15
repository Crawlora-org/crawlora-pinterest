require_relative "lib/crawlora/pinterest/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-pinterest"
  spec.version = Crawlora::Pinterest::VERSION
  spec.summary = "Pinterest API client for Crawlora (8 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Pinterest API. Access search, pins, boards, ideas, categories, and public user profiles. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-pinterest", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-pinterest/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
