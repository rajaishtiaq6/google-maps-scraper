"""
CSV storage handler for Google Maps Scraper.
"""
import csv
import logging
import os
from pathlib import Path
from typing import List

from modules.models import BusinessListing

# Logger
log = logging.getLogger("maps_scraper")


class CSVStorage:
    """CSV file storage handler for business listings"""

    def __init__(self, output_file: str = "result.csv", append_mode: bool = False):
        """
        Initialize CSV storage
        
        Args:
            output_file: Path to the output CSV file
            append_mode: If True, append to existing file. If False, overwrite.
        """
        self.output_file = Path(output_file)
        self.append_mode = append_mode
        
        # CSV field names
        self.fieldnames = [
            'name',
            'place_id',
            'google_maps_url',
            'address',
            'phone',
            'website',
            'rating',
            'reviews_count',
            'category',
            'price_level',
            'latitude',
            'longitude',
            'hours',
            'hours_detailed',
            'photos',
            'attributes',
            'search_query',
            'scraped_at'
        ]

    def save_businesses(self, businesses: List[BusinessListing]) -> bool:
        """
        Save business listings to CSV file with production-ready error handling

        Args:
            businesses: List of BusinessListing objects to save

        Returns:
            True if successful, False otherwise
        """
        if not businesses:
            log.warning("No businesses to save")
            return False

        try:
            # Create directory if it doesn't exist
            self.output_file.parent.mkdir(parents=True, exist_ok=True)

            # Check if file exists and we're in append mode
            file_exists = self.output_file.exists()
            write_header = not (file_exists and self.append_mode)

            # Determine file mode
            mode = 'a' if (file_exists and self.append_mode) else 'w'

            log.info(f"Saving {len(businesses)} businesses to {self.output_file}")
            log.info(f"Mode: {'Append' if self.append_mode else 'Overwrite'}")

            # Create backup if overwriting existing file
            if mode == 'w' and file_exists:
                backup_path = self.output_file.with_suffix('.csv.bak')
                try:
                    import shutil
                    shutil.copy2(self.output_file, backup_path)
                    log.info(f"Created backup: {backup_path}")
                except Exception as e:
                    log.warning(f"Could not create backup: {e}")

            with open(self.output_file, mode, newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=self.fieldnames)

                # Write header if needed
                if write_header:
                    writer.writeheader()

                # Write business data
                for business in businesses:
                    try:
                        writer.writerow(business.to_dict())
                    except Exception as e:
                        log.warning(f"Error writing business {business.name}: {e}")
                        continue

            log.info(f"✅ Successfully saved {len(businesses)} businesses to {self.output_file}")
            return True

        except PermissionError:
            log.error(f"Permission denied: Cannot write to {self.output_file}")
            return False
        except IOError as e:
            log.error(f"IO error saving to CSV: {e}")
            return False
        except Exception as e:
            log.error(f"Unexpected error saving to CSV: {e}")
            return False

    def load_existing_place_ids(self) -> set:
        """
        Load existing place IDs from CSV file (useful for append mode)
        
        Returns:
            Set of existing place IDs
        """
        existing_ids = set()
        
        if not self.output_file.exists():
            return existing_ids
        
        try:
            with open(self.output_file, 'r', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    if 'place_id' in row and row['place_id']:
                        existing_ids.add(row['place_id'])
            
            log.info(f"Loaded {len(existing_ids)} existing place IDs from {self.output_file}")
            
        except Exception as e:
            log.warning(f"Could not load existing place IDs: {e}")
        
        return existing_ids

    def get_file_info(self) -> dict:
        """
        Get information about the CSV file
        
        Returns:
            Dictionary with file information
        """
        if not self.output_file.exists():
            return {
                'exists': False,
                'path': str(self.output_file),
                'size': 0,
                'row_count': 0
            }
        
        try:
            row_count = 0
            with open(self.output_file, 'r', encoding='utf-8') as csvfile:
                reader = csv.reader(csvfile)
                row_count = sum(1 for row in reader) - 1  # Subtract header
            
            return {
                'exists': True,
                'path': str(self.output_file),
                'size': self.output_file.stat().st_size,
                'row_count': max(0, row_count)
            }
            
        except Exception as e:
            log.warning(f"Could not get file info: {e}")
            return {
                'exists': True,
                'path': str(self.output_file),
                'size': 0,
                'row_count': 0
            }

