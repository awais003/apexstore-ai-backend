import random
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from apps.catalog.models import Product


class Command(BaseCommand):
    help = "Seeds ApexStore AI with 30 products including AI Metadata"

    def handle(self, *args, **kwargs):
        # Sample AI Tags for randomization
        tech_tags = [
            "AI-Enabled",
            "Next-Gen",
            "High-Performance",
            "Eco-Friendly",
            "Premium",
            "Beta",
            "Top-Rated",
        ]
        velocities = ["Fast", "Medium", "Slow", "Stagnant"]

        products_data = [
            {
                "name": "Neural Link Pro",
                "price": 250.00,
                "sku": "APX-NLP-01",
                "desc": "High-fidelity brain-computer interface.",
            },
            {
                "name": "Quantum Drone X1",
                "price": 1200.00,
                "sku": "APX-QDX-02",
                "desc": "Stabilized drone with quantum encryption.",
            },
            {
                "name": "Bio-Metric Ring",
                "price": 150.00,
                "sku": "APX-BMR-03",
                "desc": "Continuous health and sleep tracking.",
            },
            {
                "name": "Holo-Glass G2",
                "price": 850.00,
                "sku": "APX-HGG-04",
                "desc": "Augmented reality glasses for developers.",
            },
            {
                "name": "Pulse Core Watch",
                "price": 299.00,
                "sku": "APX-PCW-05",
                "desc": "Tactical smartwatch with solar charging.",
            },
            {
                "name": "Echo Buds AI",
                "price": 129.99,
                "sku": "APX-EBA-06",
                "desc": "Noise-cancelling buds with AI translation.",
            },
            {
                "name": "Apex Workstation Z",
                "price": 3500.00,
                "sku": "APX-AWZ-07",
                "desc": "Threadripper powered AI training station.",
            },
            {
                "name": "Nano-SSD 4TB",
                "price": 450.00,
                "sku": "APX-NSS-08",
                "desc": "Ultra-fast NVMe with thermal protection.",
            },
            {
                "name": "Core-Link Hub",
                "price": 89.00,
                "sku": "APX-CLH-09",
                "desc": "12-in-1 USB-C docking station.",
            },
            {
                "name": "Titan GPU Cooler",
                "price": 120.00,
                "sku": "APX-TGC-10",
                "desc": "Liquid cooling loop for high-end GPUs.",
            },
            {
                "name": "Aero Keyboard K9",
                "price": 175.00,
                "sku": "APX-AKK-11",
                "desc": "Mechanical wireless keyboard.",
            },
            {
                "name": "Omni-Guard Camera",
                "price": 199.00,
                "sku": "APX-OGC-12",
                "desc": "360-degree AI surveillance camera.",
            },
            {
                "name": "Lumina Smart Bulb",
                "price": 45.00,
                "sku": "APX-LSB-13",
                "desc": "RGB smart lighting with Zigbee support.",
            },
            {
                "name": "Termo-Logic Stat",
                "price": 210.00,
                "sku": "APX-TLS-14",
                "desc": "Self-learning smart thermostat.",
            },
            {
                "name": "Aqua-Sense Valve",
                "price": 135.00,
                "sku": "APX-ASV-15",
                "description": "Smart water leak detector.",
            },
            {
                "name": "Swift-Vacuum V2",
                "price": 499.00,
                "sku": "APX-SVV-16",
                "description": "Lidar-based autonomous vacuum.",
            },
            {
                "name": "Carbon Fiber Wallet",
                "price": 65.00,
                "sku": "APX-CFW-17",
                "description": "RFID blocking minimalist wallet.",
            },
            {
                "name": "Titanium Water Flask",
                "price": 80.00,
                "sku": "APX-TWF-18",
                "description": "Double-walled vacuum insulated titanium.",
            },
            {
                "name": "Solar Nomad Pack",
                "price": 150.00,
                "sku": "APX-SNP-19",
                "description": "Backpack with integrated solar panel.",
            },
            {
                "name": "Zen-Flow Desk Mat",
                "price": 35.00,
                "sku": "APX-ZFD-20",
                "description": "Anti-fray felt desk pad.",
            },
            {
                "name": "GPT Edge Box",
                "price": 320.00,
                "sku": "APX-GEB-21",
                "description": "Local LLM inference hardware.",
            },
            {
                "name": "Dev-Key HSM",
                "price": 95.00,
                "sku": "APX-DKH-22",
                "description": "Hardware security module.",
            },
            {
                "name": "Code-Flow Monitor",
                "price": 450.00,
                "sku": "APX-CFM-23",
                "description": "Vertical 4K monitor.",
            },
            {
                "name": "Flux-Cap Powerbank",
                "price": 110.00,
                "sku": "APX-FCP-24",
                "description": "25000mAh powerbank with 100W PD.",
            },
            {
                "name": "Sonic-Wave Brush",
                "price": 85.00,
                "sku": "APX-SWT-25",
                "description": "Ultrasonic smart toothbrush.",
            },
            {
                "name": "E-Ink Reader Pro",
                "price": 280.00,
                "sku": "APX-ERP-26",
                "description": "10-inch E-Ink tablet.",
            },
            {
                "name": "Ghost-Net Router",
                "price": 340.00,
                "sku": "APX-GNR-27",
                "description": "Tri-band Wi-Fi 7 router.",
            },
            {
                "name": "Vortex Gaming Chair",
                "price": 399.00,
                "sku": "APX-VGC-28",
                "description": "Ergonomic chair with haptics.",
            },
            {
                "name": "Synapse VR Mat",
                "price": 125.00,
                "sku": "APX-SVM-29",
                "description": "Directional mat for VR immersion.",
            },
            {
                "name": "Gravity Pen G1",
                "price": 45.00,
                "sku": "APX-GPG-30",
                "description": "Balanced metal pen for designers.",
            },
        ]

        count = 0
        for item in products_data:
            # Generate AI metadata
            ai_metadata = {
                "ai_tags": random.sample(tech_tags, k=random.randint(2, 4)),
                "ai_score": round(random.uniform(0.75, 0.99), 2),
                "inventory_velocity": random.choice(velocities),
            }

            product, created = Product.objects.get_or_create(
                sku=item["sku"],
                defaults={
                    "name": item["name"],
                    "slug": slugify(item["name"]),
                    "description": item.get("desc") or item.get("description"),
                    "price": item["price"],
                    "stock_quantity": random.randint(10, 100),
                    "low_stock_threshold": 10,
                    "is_active": True,
                    "is_indexed": True,
                    "is_tagged": True,
                    "metadata": ai_metadata,  # THIS STORES THE AI FIELDS
                },
            )
            if created:
                count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully seeded {count} products with AI metadata."
            )
        )
