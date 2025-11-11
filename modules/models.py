"""
Data models for Google Maps Scraper.
"""
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class BusinessListing:
    """
    Data class representing a business listing extracted from Google Maps.
    """
    # Basic Information
    name: str = ""
    place_id: str = ""
    google_maps_url: str = ""
    
    # Contact Information
    address: str = ""
    phone: str = ""
    website: str = ""
    
    # Ratings & Reviews
    rating: float = 0.0
    reviews_count: int = 0
    
    # Business Details
    category: str = ""
    price_level: str = ""
    
    # Location
    latitude: float = 0.0
    longitude: float = 0.0
    
    # Hours
    hours: str = ""
    hours_detailed: dict = field(default_factory=dict)
    
    # Additional Information
    photos: List[str] = field(default_factory=list)
    attributes: dict = field(default_factory=dict)  # wheelchair_accessible, delivery, etc.
    
    # Metadata
    search_query: str = ""
    scraped_at: str = ""
    
    def to_dict(self) -> dict:
        """Convert BusinessListing to dictionary"""
        return {
            'name': self.name,
            'place_id': self.place_id,
            'google_maps_url': self.google_maps_url,
            'address': self.address,
            'phone': self.phone,
            'website': self.website,
            'rating': self.rating,
            'reviews_count': self.reviews_count,
            'category': self.category,
            'price_level': self.price_level,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'hours': self.hours,
            'hours_detailed': self.hours_detailed,
            'photos': ','.join(self.photos) if self.photos else '',
            'attributes': str(self.attributes) if self.attributes else '',
            'search_query': self.search_query,
            'scraped_at': self.scraped_at
        }

