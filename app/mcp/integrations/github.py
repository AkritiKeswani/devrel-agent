import aiohttp
from typing import Dict, Any, List, Optional
import structlog
from app.core.config import settings

logger = structlog.get_logger()

class GitHubIntegration:
    """GitHub API integration"""
    
    def __init__(self):
        self.base_url = "https://api.github.com"
        self.headers = {
            "Authorization": f"token {settings.GITHUB_ACCESS_TOKEN}",
            "Accept": "application/vnd.github.v3+json",
            "User-Agent": "DevRelAgent/1.0"
        }
    
    async def get_issues(self, 
                        repo: str, 
                        state: str = "open",
                        labels: Optional[List[str]] = None) -> List[Dict[str, Any]]:
        """Get issues for a repository"""
        try:
            url = f"{self.base_url}/repos/{repo}/issues"
            params = {
                "state": state,
                "per_page": 100
            }
            
            if labels:
                params["labels"] = ",".join(labels)
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, headers=self.headers, params=params) as response:
                    if response.status == 200:
                        issues = await response.json()
                        logger.info(f"Retrieved {len(issues)} issues from {repo}")
                        return issues
                    else:
                        logger.error(f"Failed to get issues: {response.status}")
                        return []
                        
        except Exception as e:
            logger.error(f"Error getting GitHub issues: {e}")
            return []
    
    async def get_issue(self, repo: str, issue_number: int) -> Dict[str, Any]:
        """Get a specific issue"""
        try:
            url = f"{self.base_url}/repos/{repo}/issues/{issue_number}"
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, headers=self.headers) as response:
                    if response.status == 200:
                        issue = await response.json()
                        logger.info(f"Retrieved issue #{issue_number} from {repo}")
                        return issue
                    else:
                        logger.error(f"Failed to get issue: {response.status}")
                        return {}
                        
        except Exception as e:
            logger.error(f"Error getting GitHub issue: {e}")
            return {}
    
    async def create_issue(self, 
                          repo: str, 
                          title: str, 
                          body: str,
                          labels: Optional[List[str]] = None) -> Dict[str, Any]:
        """Create a new issue"""
        try:
            url = f"{self.base_url}/repos/{repo}/issues"
            data = {
                "title": title,
                "body": body
            }
            
            if labels:
                data["labels"] = labels
            
            async with aiohttp.ClientSession() as session:
                async with session.post(url, headers=self.headers, json=data) as response:
                    if response.status == 201:
                        issue = await response.json()
                        logger.info(f"Created issue in {repo}: {title}")
                        return issue
                    else:
                        logger.error(f"Failed to create issue: {response.status}")
                        return {}
                        
        except Exception as e:
            logger.error(f"Error creating GitHub issue: {e}")
            return {}
    
    async def add_comment(self, repo: str, issue_number: int, comment: str) -> Dict[str, Any]:
        """Add a comment to an issue"""
        try:
            url = f"{self.base_url}/repos/{repo}/issues/{issue_number}/comments"
            data = {"body": comment}
            
            async with aiohttp.ClientSession() as session:
                async with session.post(url, headers=self.headers, json=data) as response:
                    if response.status == 201:
                        comment_data = await response.json()
                        logger.info(f"Added comment to issue #{issue_number} in {repo}")
                        return comment_data
                    else:
                        logger.error(f"Failed to add comment: {response.status}")
                        return {}
                        
        except Exception as e:
            logger.error(f"Error adding GitHub comment: {e}")
            return {}
    
    async def get_repository(self, repo: str) -> Dict[str, Any]:
        """Get repository information"""
        try:
            url = f"{self.base_url}/repos/{repo}"
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, headers=self.headers) as response:
                    if response.status == 200:
                        repo_data = await response.json()
                        logger.info(f"Retrieved repository info for {repo}")
                        return repo_data
                    else:
                        logger.error(f"Failed to get repository: {response.status}")
                        return {}
                        
        except Exception as e:
            logger.error(f"Error getting GitHub repository: {e}")
            return {}
    
    async def search_issues(self, 
                           query: str, 
                           repo: Optional[str] = None,
                           state: str = "open") -> List[Dict[str, Any]]:
        """Search for issues"""
        try:
            url = f"{self.base_url}/search/issues"
            search_query = query
            
            if repo:
                search_query = f"repo:{repo} {query}"
            
            params = {
                "q": search_query,
                "state": state,
                "per_page": 100
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, headers=self.headers, params=params) as response:
                    if response.status == 200:
                        result = await response.json()
                        issues = result.get("items", [])
                        logger.info(f"Found {len(issues)} issues matching query: {query}")
                        return issues
                    else:
                        logger.error(f"Failed to search issues: {response.status}")
                        return []
                        
        except Exception as e:
            logger.error(f"Error searching GitHub issues: {e}")
            return [] 