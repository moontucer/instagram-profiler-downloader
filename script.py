#!/usr/bin/env python3
"""
Instagram Profile Downloader
Downloads all content from a public Instagram profile and organizes it into folders.
"""

import instaloader
import os
import sys
import shutil
from pathlib import Path
from datetime import datetime


class InstagramDownloader:
    def __init__(self, profile_url):
        """Initialize the downloader with a profile URL."""
        self.loader = instaloader.Instaloader(
            download_videos=True,
            download_video_thumbnails=False,
            download_geotags=False,
            download_comments=False,
            save_metadata=False,
            compress_json=False,
            post_metadata_txt_pattern='',
            max_connection_attempts=3
        )
        
        # Extract username from URL
        self.username = self.extract_username(profile_url)
        
        # Create base download directory
        self.base_dir = Path(f"downloads/{self.username}")
        self.stories_dir = self.base_dir / "stories"
        self.videos_dir = self.base_dir / "videos"
        self.posts_dir = self.base_dir / "posts"
        
        # Create directories
        self.create_directories()
        
    def extract_username(self, url):
        """Extract username from Instagram URL."""
        url = url.rstrip('/')
        
        # Handle different URL formats
        if 'instagram.com/' in url:
            parts = url.split('instagram.com/')[-1].split('/')
            username = parts[0]
        else:
            username = url
            
        return username
    
    def create_directories(self):
        """Create necessary directories for organizing downloads."""
        self.stories_dir.mkdir(parents=True, exist_ok=True)
        self.videos_dir.mkdir(parents=True, exist_ok=True)
        self.posts_dir.mkdir(parents=True, exist_ok=True)
        print(f"✓ Created directories in: {self.base_dir}")
    
    def download_profile(self):
        """Download all content from the profile."""
        try:
            print(f"\n📱 Loading profile: {self.username}")
            profile = instaloader.Profile.from_username(
                self.loader.context, 
                self.username
            )
            
            print(f"✓ Profile found: {profile.full_name}")
            print(f"  Posts: {profile.mediacount}")
            print(f"  Followers: {profile.followers}")
            print(f"  Following: {profile.followees}")
            
            # Download posts
            print("\n📥 Downloading posts...")
            self.download_posts(profile)
            
            # Download stories (if available)
            print("\n📥 Downloading stories...")
            self.download_stories(profile)
            
            # Organize downloaded files
            print("\n📁 Organizing files...")
            self.organize_files()
            
            print(f"\n✅ Download complete! Files saved to: {self.base_dir}")
            
        except instaloader.exceptions.ProfileNotExistsException:
            print(f"❌ Error: Profile '{self.username}' does not exist.")
            sys.exit(1)
        except instaloader.exceptions.PrivateProfileNotFollowedException:
            print(f"❌ Error: Profile '{self.username}' is private.")
            sys.exit(1)
        except Exception as e:
            print(f"❌ Error: {str(e)}")
            sys.exit(1)
    
    def download_posts(self, profile):
        """Download all posts from the profile."""
        temp_dir = Path(f"temp_{self.username}")
        temp_dir.mkdir(exist_ok=True)
        
        post_count = 0
        for post in profile.get_posts():
            try:
                # Download post with instaloader
                self.loader.download_post(post, target=str(temp_dir))
                post_count += 1
                print(f"  Downloaded post {post_count}/{profile.mediacount}")
            except Exception as e:
                print(f"  ⚠️  Failed to download post: {str(e)}")
        
        print(f"✓ Downloaded {post_count} posts")
    
    def download_stories(self, profile):
        """Download stories if available."""
        try:
            temp_dir = Path(f"temp_{self.username}")
            temp_dir.mkdir(exist_ok=True)
            
            story_count = 0
            for story in self.loader.get_stories(userids=[profile.userid]):
                for item in story.get_items():
                    self.loader.download_storyitem(item, target=str(temp_dir))
                    story_count += 1
                    
            if story_count > 0:
                print(f"✓ Downloaded {story_count} stories")
            else:
                print("  No active stories found")
                
        except Exception as e:
            print(f"  ⚠️  Could not download stories (might require login): {str(e)}")
    
    def organize_files(self):
        """Organize downloaded files into appropriate folders."""
        temp_dir = Path(f"temp_{self.username}")
        
        if not temp_dir.exists():
            return
        
        video_count = 0
        image_count = 0
        story_count = 0
        
        for file in temp_dir.iterdir():
            if file.is_file():
                filename = file.name
                
                # Determine file type and move to appropriate folder
                if 'story' in filename.lower():
                    # Stories
                    destination = self.stories_dir / filename
                    shutil.move(str(file), str(destination))
                    story_count += 1
                    
                elif filename.endswith(('.mp4', '.mov')):
                    # Videos (including reels)
                    destination = self.videos_dir / filename
                    shutil.move(str(file), str(destination))
                    video_count += 1
                    
                elif filename.endswith(('.jpg', '.jpeg', '.png')):
                    # Images/Posts
                    destination = self.posts_dir / filename
                    shutil.move(str(file), str(destination))
                    image_count += 1
                    
                else:
                    # Other files (metadata, etc.) - move to base directory
                    destination = self.base_dir / filename
                    shutil.move(str(file), str(destination))
        
        # Remove temporary directory
        if temp_dir.exists():
            shutil.rmtree(temp_dir)
        
        print(f"✓ Organized files:")
        print(f"  - Stories: {story_count}")
        print(f"  - Videos: {video_count}")
        print(f"  - Images: {image_count}")


def main():
    """Main function to run the downloader."""
    print("=" * 60)
    print("Instagram Profile Downloader")
    print("=" * 60)
    
    # Get profile URL from user
    if len(sys.argv) > 1:
        profile_url = sys.argv[1]
    else:
        profile_url = input("\nEnter Instagram profile URL or username: ").strip()
    
    if not profile_url:
        print("❌ Error: No profile URL provided.")
        sys.exit(1)
    
    # Create downloader and start downloading
    downloader = InstagramDownloader(profile_url)
    downloader.download_profile()


if __name__ == "__main__":
    main()

