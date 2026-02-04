#!/bin/bash

# Download placeholder images from picsum.photos (tech/workspace themed)
curl -L "https://picsum.photos/400/300?random=1" -o feature-dsa.jpg 2>/dev/null
curl -L "https://picsum.photos/400/300?random=2" -o feature-system-design.jpg 2>/dev/null
curl -L "https://picsum.photos/400/300?random=3" -o feature-interviews.jpg 2>/dev/null
curl -L "https://picsum.photos/400/300?random=4" -o feature-low-level.jpg 2>/dev/null
curl -L "https://picsum.photos/400/300?random=5" -o feature-behavioral.jpg 2>/dev/null
curl -L "https://picsum.photos/400/300?random=6" -o feature-blogs.jpg 2>/dev/null
