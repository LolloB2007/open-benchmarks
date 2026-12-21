# Local driver packaging
Saved 2026-11-15 | Deployment guide

All Q4 test builds use the workstation's bundled allocator and driver. Download caches are cleared after installation. A fresh launch may need to initialize image processing buffers, so peak measurement includes both initialization and inference. Lab reports distinguish peak shared allocation from compressed weights on disk. A small weights file alone does not establish that the model can run within an allocation limit.
