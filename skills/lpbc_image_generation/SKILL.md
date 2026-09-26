     1	---
     2	name: image_generation
     3	description: |-
     4	  Create an image based on a text description using AI image generation.
     5	
     6	  ### Features:
     7	  - Generate high-quality images from text prompts
     8	  - Support conditional opaque image size combinations: 1K supports 1:1, 3:2, 2:3; 2K supports 1:1, 16:9; 4K supports 16:9, 9:16.
     9	  - Support multiple resolutions: 1K, 2K, 4K. Default is 1K.
    10	  - If the background is transparent, only supports 1:1, 3:2, 2:3 ratios and 1K resolution.
    11	  - Support background color: opaque (default) or transparent
    12	  - Support JPG, JPEG, PNG format output with high resolution (only support png for transparent)
    13	
    14	  ### Usage Guidelines:
    15	  - Provide detailed, descriptive prompts for better results
    16	  - Include specific details about style, composition, colors, and mood
    17	  - Use clear, descriptive language for best image quality
    18	  - Specify output file path with .jpg, .jpeg, .png extension (only support png for transparent)
    19	
    20	  ### Best Practices:
    21	  - Be specific about visual elements (lighting, perspective, style)
    22	  - Include artistic style references when desired
    23	  - Describe composition and framing details
    24	  - Mention color schemes and atmosphere
    25	---
    26	
    27	# Image Generation
    28	
    29	Use this skill to create an image from a text description with AI image
    30	generation, then save it locally and display it to the user.
    31	
    32	> **Working directory:** Every `scripts/...` path below is relative to the
    33	> plugin root (the directory containing `kimi.plugin.json`). Run these commands
    34	> from the plugin root, or use an absolute path. The skill directory does not
    35	> contain a `scripts/` subdirectory.
    36	>
    37	> ```bash
    38	> cd <plugin-root>
    39	> python3 scripts/image_generation_tool.py ...
    40	> ```
    41	
    42	## Setup
    43	
    44	Before the first use, ensure the agent-gw Python SDK (version 0.2.6 or newer) is installed. This checks the current environment and installs or upgrades it only when needed:
    45	
    46	```bash
    47	python3 scripts/image_generation_tool.py ensure-deps
    48	```
    49	
    50	The SDK needs an API key from `api_key=...`, `KIMI_API_KEY`, or
    51	`~/.kimi/agent-gw.json`.
    52	
    53	## Parameters
    54	
    55	- `description` (required): detailed text description of the image to generate.
    56	- `ratio`: one of `1:1, 3:2, 2:3, 16:9, 9:16`. Default `1:1`.
    57	- `resolution`: one of `1K, 2K, 4K`. Default `1K`.
    58	  Opaque background supports only these combinations:
    59	  `1K`: `1:1` (`1024x1024`), `3:2` (`1536x1024`), `2:3` (`1024x1536`);
    60	  `2K`: `1:1` (`2048x2048`), `16:9` (`2048x1152`);
    61	  `4K`: `16:9` (`3840x2160`), `9:16` (`2160x3840`).
    62	  Transparent background only supports `1K` with `1:1, 3:2, 2:3`.
    63	- `background`: `opaque` (default) or `transparent`.
    64	- `reference_image`: public URL(s) that guide the generation. Repeat
    65	  `--reference-image` for multiple. The gateway only accepts public URLs, so a
    66	  local image must be converted with `image-to-url` first (see "Reference
    67	  images" below); passing a local path to `generate` is rejected.
    68	- `output` (required): local output path ending in `.jpg`, `.jpeg`, or `.png`.
    69	  Transparent background must use `.png`.
    70	
    71	## Workflow
    72	
    73	1. Build a detailed, descriptive `description` from the user's request: include
    74	   subject, style, composition, lighting, colors, and mood.
    75	2. Choose `ratio`, `resolution`, and `background`. Enforce the supported
    76	   combinations. For opaque images: `1K` allows `1:1 / 3:2 / 2:3`; `2K`
    77	   allows `1:1 / 16:9`; `4K` allows `16:9 / 9:16`. Transparent only allows
    78	   `1:1 / 3:2 / 2:3` ratios, `1K` resolution, and PNG output.
    79	3. Pick an `output` file path with a matching extension.
    80	4. If the user supplies reference images, they must be public URLs. For any
    81	   local image (a file on the execution environment, whether that is a sandbox
    82	   or the client's local machine), first run the `image-to-url` command to
    83	   upload it and get a public URL, then pass that URL with `--reference-image`.
    84	   The gateway only accepts public reference URLs; passing a local path to
    85	   `generate` is rejected.
    86	5. Run the `generate` command (see "Script"). It calls `generate_image` on the
    87	   gateway, reads `media.url` / `media.mime_type` from the response, and
    88	   downloads the image to your `output` path with `curl` (the extension is
    89	   corrected to match `mime_type`).
    90	6. If the call fails, explain the failure reason from the printed error. Do not
    91	   invent an image or a local path.
    92	7. On success, the script prints the saved file path. Then **display the image
    93	   to the user by calling the `readFile` tool on that path**. Reading the image
    94	   to show it is the model's job, not this plugin's work.
    95	
    96	## Reference images
    97	
    98	The plugin runs in an execution environment that may be a sandbox or the
    99	client's local machine. Either way, the gateway's `reference_image_urls` must be
   100	public URLs, so any local reference image has to be converted first. This is an
   101	explicit, separate step — `generate` does **not** accept local paths.
   102	
   103	Convert each local image to a public URL with `image-to-url` (it uploads the
   104	file via the agent-gw `upload_storage` API and returns the public `signed_url`),
   105	then pass the printed public URL to `generate` with `--reference-image`:
   106	
   107	```bash
   108	python3 scripts/image_generation_tool.py image-to-url --image-path /path/to/local.png
   109	```
   110	
   111	## Script
   112	
   113	Use the bundled script from the plugin directory.
   114	
   115	Generate an image:
   116	
   117	```bash
   118	python3 scripts/image_generation_tool.py generate \
   119	  --description "A serene mountain lake at sunrise, soft golden light, mirror reflection, ultra detailed" \
   120	  --ratio "16:9" \
   121	  --resolution "2K" \
   122	  --background "opaque" \
   123	  --output "/path/to/output.png"
   124	```
   125	
   126	Convert a local reference image to a public URL first, then pass that URL:
   127	
   128	```bash
   129	# Step 1: upload the local image, capture the printed public URL
   130	python3 scripts/image_generation_tool.py image-to-url --image-path /path/to/local_ref.png
   131	
   132	# Step 2: pass public URLs (only) to generate
   133	python3 scripts/image_generation_tool.py generate \
   134	  --description "Same character in a snowy forest, cinematic" \
   135	  --ratio "3:2" \
   136	  --reference-image "https://example.com/ref1.jpg" \
   137	  --reference-image "https://<public-url-from-step-1>" \
   138	  --output "/path/to/output.jpg"
   139	```
   140	
   141	The script:
   142	
   143	- `generate` accepts only public `--reference-image` URLs and sends them as
   144	  `reference_image_urls`; a local path is rejected with a hint to use
   145	  `image-to-url`
   146	- `image-to-url` uploads a local image via the agent-gw `upload_storage` API and
   147	  prints the resulting public `signed_url`
   148	- sends `{"description", "ratio", "resolution", "background",
   149	  "reference_image_urls"}` to the gateway `generate_image` API
   150	- reads the generated `media.url` and `media.mime_type` from the response
   151	- downloads the image to the `--output` path with `curl`, naming the file by
   152	  `mime_type` (png/jpg)
   153	- prints the saved path and a reminder to display it with `readFile`
   154	
   155	`generate_image` response shape (`resp.json()`):
   156	
   157	```python
   158	{
   159	    "media": {
   160	        "url": str,        # public URL of the generated image
   161	        "mime_type": str,  # e.g. "image/png" or "image/jpeg"
   162	    }
   163	}
   164	```
   165	
   166	> This skill uses the agent-gw Python SDK: `client.tools.generate_image(...)`
   167	> for generation and `client.upload_storage(...)` (which returns a public
   168	> `signed_url`) to turn a local reference image into a public URL.
   169	