#!/usr/bin/env python3
"""
Example usage scripts for Google Maps Scraper
==============================================

This file contains example code showing different ways to use the scraper.
You can run these examples or use them as templates for your own scripts.
"""

import logging
from modules.maps_scraper import GoogleMapsScraper
from modules.csv_storage import CSVStorage


def setup_logging():
    """Setup basic logging"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )


def example_1_basic_scrape():
    """
    Example 1: Basic scraping
    Scrape 10 coffee shops in New York
    """
    print("\n" + "="*60)
    print("Example 1: Basic Scraping")
    print("="*60)
    
    scraper = GoogleMapsScraper(
        search_query="Coffee shops in New York",
        total_results=10,
        headless=True
    )
    
    businesses = scraper.scrape()
    
    csv_storage = CSVStorage(output_file="example_1_coffee_shops.csv")
    csv_storage.save_businesses(businesses)
    
    print(f"✅ Scraped {len(businesses)} coffee shops")


def example_2_restaurants():
    """
    Example 2: Restaurant research
    Scrape Italian restaurants in Chicago
    """
    print("\n" + "="*60)
    print("Example 2: Restaurant Research")
    print("="*60)
    
    scraper = GoogleMapsScraper(
        search_query="Italian restaurants in Chicago",
        total_results=25,
        headless=True
    )
    
    businesses = scraper.scrape()
    
    csv_storage = CSVStorage(output_file="example_2_restaurants.csv")
    csv_storage.save_businesses(businesses)
    
    print(f"✅ Scraped {len(businesses)} restaurants")


def example_3_multiple_searches():
    """
    Example 3: Multiple searches
    Scrape different types of businesses and save to separate files
    """
    print("\n" + "="*60)
    print("Example 3: Multiple Searches")
    print("="*60)
    
    searches = [
        ("Hotels in Paris France", "hotels.csv", 15),
        ("Museums in London UK", "museums.csv", 10),
        ("Gyms in Los Angeles", "gyms.csv", 20),
    ]
    
    for query, output_file, count in searches:
        print(f"\nSearching: {query}")
        
        scraper = GoogleMapsScraper(
            search_query=query,
            total_results=count,
            headless=True
        )
        
        businesses = scraper.scrape()
        
        csv_storage = CSVStorage(output_file=output_file)
        csv_storage.save_businesses(businesses)
        
        print(f"✅ Saved {len(businesses)} results to {output_file}")


def example_4_append_mode():
    """
    Example 4: Append mode
    Scrape results and append to existing file
    """
    print("\n" + "="*60)
    print("Example 4: Append Mode")
    print("="*60)
    
    output_file = "example_4_combined.csv"
    
    # First search
    print("\nFirst search: Turkish restaurants in Toronto")
    scraper1 = GoogleMapsScraper(
        search_query="Turkish restaurants in Toronto Canada",
        total_results=10,
        headless=True
    )
    businesses1 = scraper1.scrape()
    
    csv_storage = CSVStorage(output_file=output_file, append_mode=False)
    csv_storage.save_businesses(businesses1)
    print(f"✅ Saved {len(businesses1)} results")
    
    # Second search - append mode
    print("\nSecond search: Turkish restaurants in Vancouver")
    scraper2 = GoogleMapsScraper(
        search_query="Turkish restaurants in Vancouver Canada",
        total_results=10,
        headless=True
    )
    businesses2 = scraper2.scrape()
    
    csv_storage = CSVStorage(output_file=output_file, append_mode=True)
    csv_storage.save_businesses(businesses2)
    print(f"✅ Appended {len(businesses2)} results")
    
    # Show final count
    file_info = csv_storage.get_file_info()
    print(f"\n📊 Total rows in {output_file}: {file_info['row_count']}")


def example_5_data_analysis():
    """
    Example 5: Data analysis
    Scrape and analyze the results
    """
    print("\n" + "="*60)
    print("Example 5: Data Analysis")
    print("="*60)
    
    scraper = GoogleMapsScraper(
        search_query="Pizza restaurants in New York",
        total_results=30,
        headless=True
    )
    
    businesses = scraper.scrape()
    
    # Save to CSV
    csv_storage = CSVStorage(output_file="example_5_pizza.csv")
    csv_storage.save_businesses(businesses)
    
    # Analyze the data
    if businesses:
        total = len(businesses)
        avg_rating = sum(b.rating for b in businesses) / total if total > 0 else 0
        total_reviews = sum(b.reviews_count for b in businesses)
        
        print(f"\n📊 Analysis Results:")
        print(f"   Total businesses: {total}")
        print(f"   Average rating: {avg_rating:.2f}")
        print(f"   Total reviews: {total_reviews}")
        
        # Find highest rated
        if businesses:
            highest_rated = max(businesses, key=lambda b: b.rating)
            print(f"   Highest rated: {highest_rated.name} ({highest_rated.rating}⭐)")
        
        # Find most reviewed
        if businesses:
            most_reviewed = max(businesses, key=lambda b: b.reviews_count)
            print(f"   Most reviewed: {most_reviewed.name} ({most_reviewed.reviews_count} reviews)")


def main():
    """Run all examples"""
    setup_logging()
    
    print("\n" + "="*60)
    print("Google Maps Scraper - Example Scripts")
    print("="*60)
    print("\nThese examples demonstrate different use cases.")
    print("You can run individual examples or all of them.")
    print("\nNote: Running all examples will take several minutes.")
    
    # Uncomment the examples you want to run:
    
    # example_1_basic_scrape()
    # example_2_restaurants()
    # example_3_multiple_searches()
    # example_4_append_mode()
    # example_5_data_analysis()
    
    print("\n" + "="*60)
    print("To run examples, uncomment them in the main() function")
    print("="*60)


if __name__ == "__main__":
    main()

