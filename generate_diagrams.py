import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

def generate_architecture_diagram():
    fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7)
    ax.axis('off')

    # Colors
    c_ui = '#E8F5E9'
    c_vm = '#E1F5FE'
    c_repo = '#FFF3E0'
    c_db = '#F3E5F5'
    border_c = '#1B5E20'

    # Title
    ax.text(5, 6.6, 'FreshCart System Architecture (MVVM & Real-Time Sync)', 
            ha='center', va='center', fontsize=14, fontweight='bold', color='#1B5E20')

    # UI Layer Box
    rect1 = patches.FancyBboxPatch((0.5, 4.4), 9, 1.7, boxstyle="round,pad=0.1", fc=c_ui, ec='#2E7D32', lw=2)
    ax.add_patch(rect1)
    ax.text(0.8, 5.8, 'UI / PRESENTATION LAYER (Jetpack Compose & Material 3)', fontsize=10, fontweight='bold', color='#1B5E20')
    
    # Sub-boxes in UI
    sub_uis = [('Customer App', 'Home, Catalog, Cart,\nOrder History, Profile'),
               ('Admin Console', 'Inventory Manager,\nStock Alerts, Order Dispatch')]
    for i, (title, desc) in enumerate(sub_uis):
        sb = patches.FancyBboxPatch((1.2 + i*4.2, 4.6), 3.8, 1.0, boxstyle="round,pad=0.08", fc='#FFFFFF', ec='#81C784', lw=1.2)
        ax.add_patch(sb)
        ax.text(3.1 + i*4.2, 5.3, title, ha='center', va='center', fontsize=9, fontweight='bold', color='#1B5E20')
        ax.text(3.1 + i*4.2, 4.85, desc, ha='center', va='center', fontsize=8, color='#374151')

    # ViewModel Layer Box
    rect2 = patches.FancyBboxPatch((0.5, 2.7), 9, 1.3, boxstyle="round,pad=0.1", fc=c_vm, ec='#0288D1', lw=2)
    ax.add_patch(rect2)
    ax.text(0.8, 3.7, 'VIEWMODEL / STATE MANAGEMENT LAYER (Kotlin Coroutines & StateFlow)', fontsize=10, fontweight='bold', color='#01579B')
    
    sub_vms = [('CustomerViewModel', 'Reactive Cart, Checkout Flow, Realtime Catalog Flow'),
               ('AdminViewModel', 'Product CRUD, Quick Price/Stock Update, Order Filter Flow')]
    for i, (title, desc) in enumerate(sub_vms):
        sb = patches.FancyBboxPatch((1.2 + i*4.2, 2.9), 3.8, 0.65, boxstyle="round,pad=0.08", fc='#FFFFFF', ec='#4FC3F7', lw=1.2)
        ax.add_patch(sb)
        ax.text(3.1 + i*4.2, 3.32, title, ha='center', va='center', fontsize=8.5, fontweight='bold', color='#0277BD')
        ax.text(3.1 + i*4.2, 3.05, desc, ha='center', va='center', fontsize=7.5, color='#374151')

    # Data Repository Layer Box
    rect3 = patches.FancyBboxPatch((0.5, 1.2), 9, 1.1, boxstyle="round,pad=0.1", fc=c_repo, ec='#EF6C00', lw=2)
    ax.add_patch(rect3)
    ax.text(0.8, 2.05, 'DATA REPOSITORY & PERSISTENCE LAYER (Realtime Synchronizer & Models)', fontsize=10, fontweight='bold', color='#E65100')
    
    sub_repos = [('Catalog & Order Models', 'Data Classes, JSON Serialization,\nIndian Rupee PriceFormatter'),
                 ('Firebase Client Engine', 'Bidirectional ValueEventListeners,\nOffline Memory Cache, Atomic Writes')]
    for i, (title, desc) in enumerate(sub_repos):
        sb = patches.FancyBboxPatch((1.2 + i*4.2, 1.35), 3.8, 0.55, boxstyle="round,pad=0.08", fc='#FFFFFF', ec='#FFB74D', lw=1.2)
        ax.add_patch(sb)
        ax.text(3.1 + i*4.2, 1.68, title, ha='center', va='center', fontsize=8.5, fontweight='bold', color='#E65100')
        ax.text(3.1 + i*4.2, 1.48, desc, ha='center', va='center', fontsize=7.5, color='#374151')

    # Cloud Database Layer Box
    rect4 = patches.FancyBboxPatch((1.8, 0.1), 6.4, 0.8, boxstyle="round,pad=0.1", fc=c_db, ec='#7B1FA2', lw=2)
    ax.add_patch(rect4)
    ax.text(5.0, 0.55, 'CLOUD NO-SQL REALTIME DATABASE', ha='center', va='center', fontsize=9.5, fontweight='bold', color='#4A148C')
    ax.text(5.0, 0.3, 'Remote Nodes: /categories  •  /products  •  /orders  •  /admin_config', ha='center', va='center', fontsize=8, color='#374151')

    # Connective Arrows
    arrow_props = dict(facecolor='#424242', edgecolor='#424242', width=1.5, headwidth=6, headlength=5)
    ax.annotate('', xy=(5, 4.4), xytext=(5, 4.0), arrowprops=arrow_props)
    ax.annotate('', xy=(5, 2.7), xytext=(5, 2.3), arrowprops=arrow_props)
    ax.annotate('', xy=(5, 1.2), xytext=(5, 0.9), arrowprops=arrow_props)

    plt.tight_layout()
    plt.savefig('docs/report_assets/architecture_diagram.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("architecture_diagram.png generated")

def generate_er_diagram():
    fig, ax = plt.subplots(figsize=(10, 6.5), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7.2)
    ax.axis('off')

    # Title
    ax.text(5, 6.8, 'FreshCart Database Entity-Relationship (ER) Schema', 
            ha='center', va='center', fontsize=14, fontweight='bold', color='#1B5E20')

    def draw_entity(x, y, w, h, title, pk, attrs, color='#E8F5E9', border='#2E7D32'):
        box = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08", fc=color, ec=border, lw=2)
        ax.add_patch(box)
        header = patches.FancyBboxPatch((x, y + h - 0.45), w, 0.45, boxstyle="round,pad=0.08", fc=border, ec=border, lw=1)
        ax.add_patch(header)
        ax.text(x + w/2, y + h - 0.22, title, ha='center', va='center', fontsize=9.5, fontweight='bold', color='#FFFFFF')
        
        ax.text(x + 0.15, y + h - 0.65, f'• [PK] {pk}', fontsize=8, fontweight='bold', color='#B71C1C')
        for i, a in enumerate(attrs):
            ax.text(x + 0.15, y + h - 0.9 - i*0.25, f'• {a}', fontsize=7.8, color='#1F2937')

    # 1. CATEGORY
    draw_entity(0.5, 3.8, 2.6, 2.4, 'CATEGORY', 'id : String',
                ['name : String', 'iconName : String', 'productCount : Int'],
                '#E8F5E9', '#2E7D32')

    # 2. PRODUCT
    draw_entity(3.8, 3.5, 2.7, 2.8, 'PRODUCT', 'id : String',
                ['name : String', 'description : String', '[FK] category : String', 
                 'price : Double', 'stock : Int', 'imageUrl : String', 
                 'isLowStock : Boolean', 'isOutOfStock : Boolean'],
                '#E1F5FE', '#0288D1')

    # 3. ORDER
    draw_entity(7.0, 3.4, 2.6, 2.9, 'ORDER', 'id : String',
                ['customerId : String', 'customerPhone : String', 'deliveryAddress : String',
                 'total : Double', 'status : String', 'createdAt : Long', 'itemCount : Int'],
                '#FFF3E0', '#EF6C00')

    # 4. ORDER_ITEM
    draw_entity(7.0, 0.4, 2.6, 2.4, 'ORDER_ITEM', 'productId : String',
                ['name : String', 'qty : Int', 'price : Double', 'subtotal : Double'],
                '#F3E5F5', '#7B1FA2')

    # 5. ADMIN_CONFIG
    draw_entity(0.5, 0.7, 2.6, 2.1, 'ADMIN_CONFIG', 'configKey : String',
                ['adminPasswordHash : String', 'storeActive : Boolean', 'lastSeeded : Long'],
                '#FFEBEE', '#C62828')

    # Relationships Lines & Text
    # Category -> Product (1 to N)
    ax.annotate('', xy=(3.8, 5.0), xytext=(3.1, 5.0),
                arrowprops=dict(arrowstyle="->", color='#2E7D32', lw=2))
    ax.text(3.45, 5.2, '1 : N\n(has)', ha='center', va='center', fontsize=8, fontweight='bold', color='#2E7D32')

    # Order -> Order_Item (1 to N)
    ax.annotate('', xy=(8.3, 2.8), xytext=(8.3, 3.4),
                arrowprops=dict(arrowstyle="->", color='#EF6C00', lw=2))
    ax.text(8.75, 3.1, '1 : N\n(contains)', ha='center', va='center', fontsize=8, fontweight='bold', color='#EF6C00')

    # Product -> Order_Item (1 to N)
    ax.annotate('', xy=(7.0, 1.6), xytext=(6.5, 3.8),
                arrowprops=dict(arrowstyle="->", color='#7B1FA2', lw=2, linestyle='--'))
    ax.text(6.4, 2.4, '1 : N\n(referenced in)', ha='center', va='center', fontsize=8, fontweight='bold', color='#7B1FA2')

    plt.tight_layout()
    plt.savefig('docs/report_assets/er_diagram.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("er_diagram.png generated")

def generate_dfd_diagram():
    fig, ax = plt.subplots(figsize=(10, 5.5), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis('off')

    ax.text(5, 5.6, 'Data Flow Diagram (Level 1 DFD) — FreshCart', 
            ha='center', va='center', fontsize=14, fontweight='bold', color='#1B5E20')

    # External Entities
    c_ent = patches.FancyBboxPatch((0.5, 3.2), 2.0, 1.4, boxstyle="square,pad=0.1", fc='#E8F5E9', ec='#1B5E20', lw=2)
    ax.add_patch(c_ent)
    ax.text(1.5, 3.9, 'Customer\n(End-User)', ha='center', va='center', fontsize=9.5, fontweight='bold', color='#1B5E20')

    a_ent = patches.FancyBboxPatch((0.5, 0.8), 2.0, 1.4, boxstyle="square,pad=0.1", fc='#FFF3E0', ec='#E65100', lw=2)
    ax.add_patch(a_ent)
    ax.text(1.5, 1.5, 'Admin\n(Store Manager)', ha='center', va='center', fontsize=9.5, fontweight='bold', color='#E65100')

    # Processes (Circles/Rounded)
    p1 = patches.Circle((4.5, 4.3), 0.85, fc='#E1F5FE', ec='#0288D1', lw=2)
    ax.add_patch(p1)
    ax.text(4.5, 4.3, '1.0\nBrowse &\nOrder Flow', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#01579B')

    p2 = patches.Circle((4.5, 1.8), 0.85, fc='#F3E5F5', ec='#7B1FA2', lw=2)
    ax.add_patch(p2)
    ax.text(4.5, 1.8, '2.0\nInventory &\nStatus Flow', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#4A148C')

    # Data Stores
    ds1 = patches.FancyBboxPatch((7.5, 3.8), 2.0, 1.0, boxstyle="round,pad=0.05", fc='#FFFFFF', ec='#0288D1', lw=2)
    ax.add_patch(ds1)
    ax.text(8.5, 4.3, 'D1: Catalog & Orders\nRealtime Store', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#0288D1')

    ds2 = patches.FancyBboxPatch((7.5, 1.3), 2.0, 1.0, boxstyle="round,pad=0.05", fc='#FFFFFF', ec='#7B1FA2', lw=2)
    ax.add_patch(ds2)
    ax.text(8.5, 1.8, 'D2: Admin Auth &\nStock Store', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#7B1FA2')

    # Flow lines
    kw = dict(arrowstyle="->", color='#374151', lw=1.5)
    # Customer to P1
    ax.annotate('Select items, place order', xy=(3.65, 4.3), xytext=(2.5, 4.1), arrowprops=kw, fontsize=7.5)
    # P1 to DS1
    ax.annotate('Save order, update stock', xy=(7.5, 4.3), xytext=(5.35, 4.3), arrowprops=kw, fontsize=7.5)
    # Admin to P2
    ax.annotate('Update price / stock', xy=(3.65, 1.8), xytext=(2.5, 1.8), arrowprops=kw, fontsize=7.5)
    # P2 to DS2 & DS1
    ax.annotate('Dispatch order / restock', xy=(7.5, 1.8), xytext=(5.35, 1.8), arrowprops=kw, fontsize=7.5)

    plt.tight_layout()
    plt.savefig('docs/report_assets/dfd_diagram.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("dfd_diagram.png generated")

def generate_contrast_chart():
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=300)
    
    components = ['Primary Text on Card', 'Secondary Text on Card', 'Button Text on Primary', 'Low Stock Badge', 'Pending Order Badge']
    actual_ratios = [16.5, 7.2, 7.5, 5.8, 5.8]
    wcag_standards = [4.5, 4.5, 4.5, 4.5, 4.5]

    y = range(len(components))
    width = 0.35

    ax.barh([p - width/2 for p in y], actual_ratios, width, label='FreshCart Implemented Ratio', color='#1B5E20')
    ax.barh([p + width/2 for p in y], wcag_standards, width, label='WCAG 2.1 AA Threshold (4.5:1)', color='#9E9E9E', hatch='//')

    ax.axvline(x=7.0, color='#B71C1C', linestyle='--', linewidth=1.2, label='WCAG AAA Threshold (7.0:1)')

    ax.set_yticks(y)
    ax.set_yticklabels(components, fontsize=9, fontweight='bold')
    ax.set_xlabel('Contrast Ratio (: 1)', fontsize=9.5, fontweight='bold', color='#191C19')
    ax.set_title('Accessibility Verification: Contrast Ratios vs WCAG 2.1 AA/AAA', fontsize=11, fontweight='bold', color='#1B5E20')
    ax.legend(loc='lower right', fontsize=8.5)
    ax.set_xlim(0, 18)

    for i, v in enumerate(actual_ratios):
        ax.text(v + 0.3, i - width/2, f'{v}:1', va='center', fontsize=8.5, fontweight='bold', color='#1B5E20')

    plt.tight_layout()
    plt.savefig('docs/report_assets/contrast_chart.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("contrast_chart.png generated")

if __name__ == '__main__':
    generate_architecture_diagram()
    generate_er_diagram()
    generate_dfd_diagram()
    generate_contrast_chart()
