import asyncio
import json
from typing import Dict, Any, List, Optional
import structlog
from app.core.config import settings
from app.mcp.integrations.github import GitHubIntegration
from app.mcp.integrations.twitter import TwitterIntegration
from app.mcp.integrations.reddit import RedditIntegration
from app.mcp.integrations.discord import DiscordIntegration

logger = structlog.get_logger()

class MCPServer:
    """Model Context Protocol server for real-time data access"""
    
    def __init__(self):
        self.integrations = {}
        self._initialize_integrations()
    
    def _initialize_integrations(self):
        """Initialize all API integrations"""
        try:
            # GitHub integration
            if settings.GITHUB_ACCESS_TOKEN:
                self.integrations['github'] = GitHubIntegration()
                logger.info("Initialized GitHub integration")
            
            # Twitter integration
            if settings.TWITTER_API_KEY and settings.TWITTER_API_SECRET:
                self.integrations['twitter'] = TwitterIntegration()
                logger.info("Initialized Twitter integration")
            
            # Reddit integration
            if settings.REDDIT_CLIENT_ID and settings.REDDIT_CLIENT_SECRET:
                self.integrations['reddit'] = RedditIntegration()
                logger.info("Initialized Reddit integration")
            
            # Discord integration
            if settings.DISCORD_BOT_TOKEN:
                self.integrations['discord'] = DiscordIntegration()
                logger.info("Initialized Discord integration")
                
        except Exception as e:
            logger.error(f"Failed to initialize integrations: {e}")
    
    async def get_github_issues(self, 
                               repo: str, 
                               state: str = "open",
                               labels: Optional[List[str]] = None) -> List[Dict[str, Any]]:
        """Get GitHub issues for a repository"""
        if 'github' not in self.integrations:
            raise Exception("GitHub integration not available")
        
        return await self.integrations['github'].get_issues(repo, state, labels)
    
    async def get_github_issue(self, repo: str, issue_number: int) -> Dict[str, Any]:
        """Get a specific GitHub issue"""
        if 'github' not in self.integrations:
            raise Exception("GitHub integration not available")
        
        return await self.integrations['github'].get_issue(repo, issue_number)
    
    async def create_github_issue(self, 
                                 repo: str, 
                                 title: str, 
                                 body: str,
                                 labels: Optional[List[str]] = None) -> Dict[str, Any]:
        """Create a GitHub issue"""
        if 'github' not in self.integrations:
            raise Exception("GitHub integration not available")
        
        return await self.integrations['github'].create_issue(repo, title, body, labels)
    
    async def search_twitter_mentions(self, 
                                     query: str, 
                                     count: int = 100) -> List[Dict[str, Any]]:
        """Search Twitter for mentions"""
        if 'twitter' not in self.integrations:
            raise Exception("Twitter integration not available")
        
        return await self.integrations['twitter'].search_mentions(query, count)
    
    async def post_tweet(self, text: str, reply_to: Optional[str] = None) -> Dict[str, Any]:
        """Post a tweet"""
        if 'twitter' not in self.integrations:
            raise Exception("Twitter integration not available")
        
        return await self.integrations['twitter'].post_tweet(text, reply_to)
    
    async def search_reddit_posts(self, 
                                 subreddit: str, 
                                 query: str,
                                 limit: int = 25) -> List[Dict[str, Any]]:
        """Search Reddit posts"""
        if 'reddit' not in self.integrations:
            raise Exception("Reddit integration not available")
        
        return await self.integrations['reddit'].search_posts(subreddit, query, limit)
    
    async def post_reddit_comment(self, 
                                 post_id: str, 
                                 comment: str) -> Dict[str, Any]:
        """Post a Reddit comment"""
        if 'reddit' not in self.integrations:
            raise Exception("Reddit integration not available")
        
        return await self.integrations['reddit'].post_comment(post_id, comment)
    
    async def get_discord_messages(self, 
                                  channel_id: str, 
                                  limit: int = 50) -> List[Dict[str, Any]]:
        """Get Discord messages from a channel"""
        if 'discord' not in self.integrations:
            raise Exception("Discord integration not available")
        
        return await self.integrations['discord'].get_messages(channel_id, limit)
    
    async def send_discord_message(self, 
                                  channel_id: str, 
                                  content: str) -> Dict[str, Any]:
        """Send a Discord message"""
        if 'discord' not in self.integrations:
            raise Exception("Discord integration not available")
        
        return await self.integrations['discord'].send_message(channel_id, content)
    
    async def get_available_integrations(self) -> List[str]:
        """Get list of available integrations"""
        return list(self.integrations.keys())
    
    async def get_integration_status(self) -> Dict[str, bool]:
        """Get status of all integrations"""
        return {
            'github': 'github' in self.integrations,
            'twitter': 'twitter' in self.integrations,
            'reddit': 'reddit' in self.integrations,
            'discord': 'discord' in self.integrations
        }

# Global MCP server instance
mcp_server = MCPServer() 