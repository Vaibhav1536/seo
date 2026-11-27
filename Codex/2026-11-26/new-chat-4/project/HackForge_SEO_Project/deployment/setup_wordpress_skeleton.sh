#!/usr/bin/env bash
# ==============================================================================
# HackForge — Milestone I: WordPress 13-Page Skeleton & Architecture Setup
# Platform: Ubuntu 24.04 LTS | Azure VM: vm-hackforge-web (40.80.88.77)
# Target Webroot: /var/www/hackforge
# Aligned with: 05_keyword_page_mapping.csv & 05_site_architecture.md
# ==============================================================================

set -euo pipefail

WP_DIR="/var/www/hackforge"

echo "=== [1/5] Verifying WP-CLI Availability ==="
if ! command -v wp &> /dev/null; then
    echo "WP-CLI not found. Installing WP-CLI to /usr/local/bin/wp..."
    curl -sS -O https://raw.githubusercontent.com/wp-cli/builds/gh-pages/phar/wp-cli.phar
    chmod +x wp-cli.phar
    sudo mv wp-cli.phar /usr/local/bin/wp
    echo "WP-CLI successfully installed: $(wp --version --allow-root)"
else
    echo "WP-CLI already installed: $(wp --version --allow-root)"
fi

echo ""
echo "=== [2/5] Configuring Core WordPress Options ==="
# Set SEO-friendly Pretty Permalinks
sudo -u www-data wp rewrite structure '/%postname%/' --path="$WP_DIR"
sudo -u www-data wp rewrite flush --path="$WP_DIR"

# Set Site Branding
sudo -u www-data wp option update blogname "HackForge" --path="$WP_DIR"
sudo -u www-data wp option update blogdescription "AI & Innovation Hackathons for Indian Students" --path="$WP_DIR"

# Keep search engines discouraged during staging/skeleton phase
sudo -u www-data wp option update blog_public 0 --path="$WP_DIR"

echo ""
echo "=== [3/5] Cleaning Default Sample Posts ==="
# Delete default "Hello world!" post if present
if sudo -u www-data wp post get 1 --path="$WP_DIR" &> /dev/null; then
    sudo -u www-data wp post delete 1 --force --path="$WP_DIR" || true
fi
# Delete default "Sample Page" (usually ID 2) if present
if sudo -u www-data wp post get 2 --path="$WP_DIR" &> /dev/null; then
    sudo -u www-data wp post delete 2 --force --path="$WP_DIR" || true
fi

echo ""
echo "=== [4/5] Creating 13-Page Hierarchical Site Architecture ==="

# 1. Homepage (Static Front Page)
HOME_ID=$(sudo -u www-data wp post create \
  --post_type=page \
  --post_title="HackForge — AI & Innovation Hackathon Platform" \
  --post_name="home" \
  --post_status="publish" \
  --post_content="<!-- wp:paragraph --><p>Welcome to <strong>HackForge</strong>, an educational hackathon resource hub tailored for college and university students in India. Explore our curated guides, practice challenges, and project blueprints.</p><!-- /wp:paragraph --><!-- wp:paragraph --><p><em>Disclaimer: HackForge is an academic student prototype (CSET489). We do not organize real competitions, collect registrations, or issue cash prizes.</em></p><!-- /wp:paragraph -->" \
  --path="$WP_DIR" --porcelain)

# Set static front page options
sudo -u www-data wp option update show_on_front page --path="$WP_DIR"
sudo -u www-data wp option update page_on_front "$HOME_ID" --path="$WP_DIR"

# 2. About Page
ABOUT_ID=$(sudo -u www-data wp post create \
  --post_type=page \
  --post_title="About HackForge" \
  --post_name="about" \
  --post_status="publish" \
  --post_content="<!-- wp:paragraph --><p>HackForge is a specialized educational portal developed as part of the CSET489 SEO Mini-Project. Our mission is to demystify collegiate hackathons for engineering and computer science students across India.</p><!-- /wp:paragraph --><!-- wp:paragraph --><p>We provide vendor-neutral guides on team formation, ideation frameworks, and competition preparation.</p><!-- /wp:paragraph -->" \
  --path="$WP_DIR" --porcelain)

# 3. Discover Hackathons (Hub)
HACKATHONS_ID=$(sudo -u www-data wp post create \
  --post_type=page \
  --post_title="Discover Hackathons" \
  --post_name="hackathons" \
  --post_status="publish" \
  --post_content="<!-- wp:paragraph --><p>Discover genuine national and collegiate hackathons across India. Learn how to evaluate organizer credibility, eligibility rules, and platform requirements.</p><!-- /wp:paragraph --><!-- wp:paragraph --><p><em>Target Query: hackathons for college students in India</em></p><!-- /wp:paragraph -->" \
  --path="$WP_DIR" --porcelain)

# 4. Challenges & Problem Statements (Hub)
CHALLENGES_ID=$(sudo -u www-data wp post create \
  --post_type=page \
  --post_title="Challenges & Problem Statements" \
  --post_name="challenges" \
  --post_status="publish" \
  --post_content="<!-- wp:paragraph --><p>Explore structured practice problem statements across key tech domains: AI/ML, FinTech, Healthcare, Agriculture, and Smart Cities.</p><!-- /wp:paragraph --><!-- wp:paragraph --><p>Learn how to decompose complex competition problem statements into realistic 24-to-48-hour Minimum Viable Product (MVP) roadmaps.</p><!-- /wp:paragraph -->" \
  --path="$WP_DIR" --porcelain)

# 5. Project Ideas (Parent Hub)
IDEAS_ID=$(sudo -u www-data wp post create \
  --post_type=page \
  --post_title="Hackathon Project Ideas" \
  --post_name="project-ideas" \
  --post_status="publish" \
  --post_content="<!-- wp:paragraph --><p>Curated hackathon project concepts categorized by difficulty, tech stack, and impact. Designed specifically for undergraduate engineering students.</p><!-- /wp:paragraph -->" \
  --path="$WP_DIR" --porcelain)

# 6. AI Project Ideas (Child of Project Ideas)
AI_IDEAS_ID=$(sudo -u www-data wp post create \
  --post_type=page \
  --post_title="AI Project Ideas for Hackathons" \
  --post_name="ai" \
  --post_parent="$IDEAS_ID" \
  --post_status="publish" \
  --post_content="<!-- wp:paragraph --><p>High-impact Artificial Intelligence, Large Language Model (LLM), and Machine Learning project blueprints suitable for 24-to-48-hour hackathon execution.</p><!-- /wp:paragraph -->" \
  --path="$WP_DIR" --porcelain)

# 7. Student Guides (Parent Hub)
GUIDES_ID=$(sudo -u www-data wp post create \
  --post_type=page \
  --post_title="Student Hackathon Guides" \
  --post_name="guides" \
  --post_status="publish" \
  --post_content="<!-- wp:paragraph --><p>Comprehensive educational tutorials covering every stage of the hackathon lifecycle: preparation, teaming, coding, and pitching.</p><!-- /wp:paragraph -->" \
  --path="$WP_DIR" --porcelain)

# 8. Guide: What is a Hackathon (Child of Guides)
WHAT_IS_ID=$(sudo -u www-data wp post create \
  --post_type=page \
  --post_title="What is a Hackathon? The Beginner's Guide" \
  --post_name="what-is-a-hackathon" \
  --post_parent="$GUIDES_ID" \
  --post_status="publish" \
  --post_content="<!-- wp:paragraph --><p>A comprehensive introductory breakdown defining hackathon formats, participant expectations, common myths, and educational benefits for college students.</p><!-- /wp:paragraph -->" \
  --path="$WP_DIR" --porcelain)

# 9. Guide: How to Prepare for a Hackathon (Child of Guides)
HOW_TO_PREP_ID=$(sudo -u www-data wp post create \
  --post_type=page \
  --post_title="How to Prepare for a Hackathon: Complete Checklist" \
  --post_name="how-to-prepare-for-a-hackathon" \
  --post_parent="$GUIDES_ID" \
  --post_status="publish" \
  --post_content="<!-- wp:paragraph --><p>Our flagship step-by-step preparation framework: pre-event tooling, teaming strategies, 24-hour sprint pacing, and jury presentation guidelines.</p><!-- /wp:paragraph -->" \
  --path="$WP_DIR" --porcelain)

# 10. Guide: Find a Hackathon Team (Child of Guides)
FIND_TEAM_ID=$(sudo -u www-data wp post create \
  --post_type=page \
  --post_title="How to Find a Hackathon Team & Assign Roles" \
  --post_name="find-a-hackathon-team" \
  --post_parent="$GUIDES_ID" \
  --post_status="publish" \
  --post_content="<!-- wp:paragraph --><p>Practical guidance on forming a balanced hackathon squad: frontend, backend, AI engineer, and presenter roles.</p><!-- /wp:paragraph -->" \
  --path="$WP_DIR" --porcelain)

# 11. FAQ Page
FAQ_ID=$(sudo -u www-data wp post create \
  --post_type=page \
  --post_title="Frequently Asked Questions (FAQ)" \
  --post_name="faq" \
  --post_status="publish" \
  --post_content="<!-- wp:paragraph --><p>Direct answers to top questions asked by Indian students regarding hackathon participation, beginner eligibility, and AI tool policies.</p><!-- /wp:paragraph -->" \
  --path="$WP_DIR" --porcelain)

# 12. Disclaimer Page
DISCLAIMER_ID=$(sudo -u www-data wp post create \
  --post_type=page \
  --post_title="Student Prototype Disclaimer" \
  --post_name="disclaimer" \
  --post_status="publish" \
  --post_content="<!-- wp:paragraph --><p><strong>Important Academic Notice:</strong> HackForge (hackforge.web) is an educational demonstration prototype created exclusively for academic assessment in CSET489 (Search Engine Optimization). It is not affiliated with any commercial entity, and does not conduct live competitions.</p><!-- /wp:paragraph -->" \
  --path="$WP_DIR" --porcelain)

# 13. Privacy Policy Page
PRIVACY_ID=$(sudo -u www-data wp post create \
  --post_type=page \
  --post_title="Privacy Policy" \
  --post_name="privacy-policy" \
  --post_status="publish" \
  --post_content="<!-- wp:paragraph --><p>HackForge values student privacy. This educational website does not collect personal user data, passwords, or payment credentials.</p><!-- /wp:paragraph -->" \
  --path="$WP_DIR" --porcelain)

echo ""
echo "=== [5/5] Creating Primary Navigation Menu ==="

# Create classic navigation menu
MENU_NAME="Primary Navigation"
if ! sudo -u www-data wp menu list --path="$WP_DIR" --fields=name | grep -q "^$MENU_NAME$"; then
    sudo -u www-data wp menu create "$MENU_NAME" --path="$WP_DIR"
    
    # Add top-level menu items
    sudo -u www-data wp menu item add-post "$MENU_NAME" "$HOME_ID" --title="Home" --path="$WP_DIR"
    sudo -u www-data wp menu item add-post "$MENU_NAME" "$HACKATHONS_ID" --title="Discover Hackathons" --path="$WP_DIR"
    sudo -u www-data wp menu item add-post "$MENU_NAME" "$CHALLENGES_ID" --title="Challenges" --path="$WP_DIR"
    
    # Project Ideas with child
    PARENT_IDEAS_MENU=$(sudo -u www-data wp menu item add-post "$MENU_NAME" "$IDEAS_ID" --title="Project Ideas" --path="$WP_DIR" --porcelain)
    sudo -u www-data wp menu item add-post "$MENU_NAME" "$AI_IDEAS_ID" --title="AI Project Ideas" --parent-id="$PARENT_IDEAS_MENU" --path="$WP_DIR"
    
    # Guides with 3 children
    PARENT_GUIDES_MENU=$(sudo -u www-data wp menu item add-post "$MENU_NAME" "$GUIDES_ID" --title="Student Guides" --path="$WP_DIR" --porcelain)
    sudo -u www-data wp menu item add-post "$MENU_NAME" "$WHAT_IS_ID" --title="What is a Hackathon?" --parent-id="$PARENT_GUIDES_MENU" --path="$WP_DIR"
    sudo -u www-data wp menu item add-post "$MENU_NAME" "$HOW_TO_PREP_ID" --title="How to Prepare" --parent-id="$PARENT_GUIDES_MENU" --path="$WP_DIR"
    sudo -u www-data wp menu item add-post "$MENU_NAME" "$FIND_TEAM_ID" --title="Find a Team" --parent-id="$PARENT_GUIDES_MENU" --path="$WP_DIR"
    
    sudo -u www-data wp menu item add-post "$MENU_NAME" "$ABOUT_ID" --title="About" --path="$WP_DIR"
    sudo -u www-data wp menu item add-post "$MENU_NAME" "$FAQ_ID" --title="FAQ" --path="$WP_DIR"
    
    # Attempt to assign to primary location if defined in theme
    sudo -u www-data wp menu location assign "$MENU_NAME" primary --path="$WP_DIR" 2>/dev/null || true
    echo "Navigation menu created and populated."
fi

echo ""
echo "=============================================================================="
echo "WordPress 13-Page Skeleton Successfully Created!"
echo "Published Page Listing:"
echo "=============================================================================="
sudo -u www-data wp post list --post_type=page --fields=ID,post_title,post_name,post_parent,post_status --path="$WP_DIR"
echo "=============================================================================="
