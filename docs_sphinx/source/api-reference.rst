API Reference
=============

Base URL
--------

``https://search.scaff.dev``

Authentication
--------------

**None required.** Scaff Search is completely free and unauthenticated.

Search Endpoint
---------------

.. code-block:: text

   GET /api/search

**Parameters:**

.. list-table::
   :header-rows: 1

   * - Parameter
     - Type
     - Default
     - Description
   * - ``q``
     - string
     - required
     - The search query
   * - ``num``
     - integer
     - 5
     - Number of results (1–20)
   * - ``lang``
     - string
     - en
     - Language code

**Response:**

.. code-block:: json

   {
     "results": [
       {
         "title": "Result title",
         "url": "https://example.com/page",
         "snippet": "Brief description of the result..."
       }
     ],
     "query": "your search query",
     "num_results": 5
   }

**Example:**

.. code-block:: bash

   curl "https://search.scaff.dev/api/search?q=scaff+search+review&num=3"

MCP Server
----------

Remote MCP endpoint: ``https://search.scaff.dev/mcp``

Supports the Model Context Protocol (MCP) streamable HTTP transport.
Compatible with Claude Code, Cursor, Windsurf, Continue.dev, and all MCP clients.

OpenAPI Specification
---------------------

Available at: ``https://search.scaff.dev/openapi.json``

Status Page
-----------

Available at: ``https://search.scaff.dev/status``
