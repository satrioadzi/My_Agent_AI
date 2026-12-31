//! MemoryBackend trait for all storage backends.

use openjarvis_core::{StrayError, RetrievalResult};
use serde_json::Value;

pub trait MemoryBackend: Send + Sync {
    fn backend_id(&self) -> &str;
    fn store(
        &self,
        content: &str,
        source: &str,
        metadata: Option<&Value>,
    ) -> Result<String, StrayError>;
    fn retrieve(
        &self,
        query: &str,
        top_k: usize,
    ) -> Result<Vec<RetrievalResult>, StrayError>;
    fn delete(&self, doc_id: &str) -> Result<bool, StrayError>;
    fn clear(&self) -> Result<(), StrayError>;
    fn count(&self) -> Result<usize, StrayError>;
}
