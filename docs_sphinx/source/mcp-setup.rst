MCP Server Setup
================

Scaff Search provides a remote MCP (Model Context Protocol) server at:

``https://search.scaff.dev/mcp``

No API key or account required. Add it to any MCP-compatible tool.

Claude Code
-----------

Add to ``~/.claude/settings.json``:

.. code-block:: json

   {
     "mcpServers": {
       "scaff-search": {
         "url": "https://search.scaff.dev/mcp"
       }
     }
   }

Or via CLI:

.. code-block:: bash

   claude mcp add scaff-search --transport http https://search.scaff.dev/mcp

Cursor
------

Add to ``~/.cursor/mcp.json``:

.. code-block:: json

   {
     "mcpServers": {
       "scaff-search": {
         "url": "https://search.scaff.dev/mcp"
       }
     }
   }

Windsurf
--------

Add to ``~/.codeium/windsurf/mcp_config.json``:

.. code-block:: json

   {
     "mcpServers": {
       "scaff-search": {
         "url": "https://search.scaff.dev/mcp"
       }
     }
   }

Continue.dev
------------

Add to ``~/.continue/config.json``:

.. code-block:: json

   {
     "experimental": {
       "modelContextProtocolServers": [
         {
           "transport": {
             "type": "http",
             "url": "https://search.scaff.dev/mcp"
           }
         }
       ]
     }
   }

OpenCode / Roo Code / Cline
---------------------------

.. code-block:: json

   {
     "mcpServers": {
       "scaff-search": {
         "url": "https://search.scaff.dev/mcp",
         "transport": "http"
       }
     }
   }
