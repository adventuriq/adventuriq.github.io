---
sidebar_position: 5
title: 🎨 Game Designer
description: The Game Designer role in AdventuriQ — what they can and can't do, how to invite one, permissions and how they relate to the Game Master.
keywords: [game-designer, role, permissions, assign, invite, gamifier, adventuriq]
---

# 🎨 Game Designer

The **Game Designer** is AdventuriQ's third role, alongside the Game Master and the Player. It is a collaborator who works under the supervision of a Game Master, with access to the Gamifier to design and set up the Adventures assigned to them. Its main purpose is to let teams share the content design workload without handing over full control of the account.

## The three AdventuriQ roles

| Role | What they do | Uses |
|---|---|---|
| **Game Master (GM)** | Creates and manages Adventures, Players and Game Designers. Full control. | Gamifier |
| **Game Designer (GD)** | Designs and sets up Adventures assigned by a GM. Limited permissions. | Gamifier |
| **Player** | Plays published Adventures. | Webapp |

## What a Game Designer can do 👑

A Game Designer has access to the Gamifier with permissions focused on **content design**:

- Edit the Adventures the Game Master has assigned to them (Missions, Challenges, settings, content).
- Access the Ranking and the Game Board of the assigned Adventures to monitor progress.
- Play the assigned Adventures in **Draft** status without spending a Token — ideal for testing the content before publishing.
- Use the **"Delete my plays"** and **"Delete my items"** buttons to reset their own test games.

## What a Game Designer CANNOT do

The Game Designer's limitations make sure that control of the account stays in the hands of the Game Master:

- **Cannot create Adventures** — only the GM can create new Adventures and then assign them to the GD.
- **Cannot buy Tokens or Licenses** — managing payments is reserved for the GM.
- **Cannot manage other Game Designers** — they can neither invite nor unlink GDs.
- **Cannot publish Adventures** — publishing (switching from Draft to Published) requires the GM's authorization.
- **Cannot access the AdventuriQ store**.
- **Cannot use the Raze button** — wiping game states in bulk is reserved for the GM.

:::warning
A Game Designer linked to a Game Master has access to **all** the Adventures assigned to them. Before assigning an Adventure, make sure the GD should have access to its content and to the data of the Players taking part in it.
:::

## How to invite a Game Designer 👑

### From the Adventure list

In the Gamifier's Adventure list, each Adventure has an **"Assign Game Designer"** button. Clicking it opens a dialog showing the available Game Designers linked to your account. Select one and confirm to give them access to that Adventure.

![Game Designer assignment dialog — list of available GDs with the option to select one and assign them to the Adventure](/img/gamifier-game-designer-asignar-modal.png)

### From the side menu

The Gamifier's side menu includes the **"My Game Designers (GD)"** section with the **"GD List"** submenu. From this screen, the GM can:

- See all the Game Designers linked to their account.
- Create a new Game Designer with the **"New Game Designer"** button.
- Open a Game Designer's details to edit them.
- Refresh the list with the **"Sync"** button.
- Filter by name, email or nickname.

![Game Designer list in the Gamifier — table with the GDs linked to the Game Master, New and Sync buttons](/img/gamifier-game-designer-listado.png)

### The Game Designer's details

When you add a Game Designer, or open an existing one, their **details** page opens, with the same layout as your [user profile](./gamifier/perfil-de-usuario.md):

- **Header** with their photo, their role and their language with its flag. When editing, the **camera** button on the photo lets you change it (JPG, PNG or GIF up to 8 MB, cropped to a square); the photo is saved automatically when uploaded. When adding a new one, the header says *You can add the photo once the user has been created.*
- **Account details**: nickname, name, email, password (required when adding; when editing, leave it blank to keep the current one), **Role** (always **Game Designer**) and **Language**: click **Change** and choose their preferred language in the window with a search box, or **No preference**. This is the language in which they'll see the Adventure content when playing in the Webapp.
- **Game Designer License**: the assigned License (purchase and expiry dates) or *No license*, with the **Select license** and **Go to the Store** buttons.

![A Game Designer's details: header with photo, Account details with the Language and the Game Designer License card](/img/gamifier-game-designer-ficha.png)

**To add a Game Designer:**

1. **My Game Designers** menu → **New**.
2. Fill in the nickname, name, email and password.
3. Under **Language**, click **Change** and choose their language (or **No preference**).
4. Under **Game Designer License**, click **Select license** and pick a free one in the License picker: each one appears with the image and name of its type and its purchase date, and you can filter by type, sort, search or double-click to pick it directly (it's the same picker as [Assign a license](aventuras/configuracion.md#-assigning-a-license) on the Adventure's details page).
5. Click **Create**. Afterwards, from their details page, you can add their photo with the camera.

![Adding a Game Designer, with the notice that the photo can be added once the user has been created](/img/gamifier-game-designer-alta.png)

:::note Game Designers only
From this page you can only add users with the **Game Designer** role, and they can't be created without a Game Designer License: below the **Create** button you'll see *A valid License must be selected.*
:::

To change the language of an existing Game Designer, open them, change the **Language** and click **Save changes**.

### Game Designer License

To link a Game Designer to your account you need an active **Game Designer License**. Licenses are bought from the AdventuriQ store (the "Monthly Game Designer" or "Annual Game Designer" product) or with the **"Buy GD License"** button in the Gamifier's account summary.

The **"Game Designers"** counter in the account summary shows how many GD licenses you have available.

## How the Game Master and the Game Designer relate

A Game Designer is **always linked** to at least one Game Master. The relationship works like this:

- A GD can be linked to **several GMs** at the same time (working for multiple accounts).
- A GM can have **several GDs** linked (a design team).
- Assignment is per Adventure: having a linked GD doesn't automatically give them access to all your Adventures — the GM explicitly assigns which ones they can edit.

## 🔐 Which Adventures each role sees and manages

Each user only sees and manages **their own** Adventures:

| Role | Sees and manages |
|---|---|
| **Game Master** | The Adventures they **own** (view, edit, publish, duplicate, export and delete them, Game Board, Ranking, statistics and Arena mode), and only **their** Game Designers (the ones linked to their account) with their data and Licenses. |
| **Game Designer** | Only the Adventures where their Game Master has **assigned them as creator** with **Assign Game Designer**. They no longer see their Game Master's other Adventures, even though they work for them. In their Adventures they work with the same design and tracking tools as the Game Master (edit, Game Board, Ranking, Arena mode, duplicate, export…), with the limitations listed in [What a Game Designer CANNOT do](#what-a-game-designer-cannot-do). |
| **Player** | The content, Ranking, voting, prizes, gallery and wall only of the Adventures they take part in. A Player can't see or delete another Player's progress. |

**To have a Game Designer work on an Adventure:**

1. In the Adventure list, click the **Assign Game Designer** button (the arrows icon next to the Adventure's **Creator**).
2. Choose the Game Designer. From that moment on, the Adventure appears in their list and they can manage it.

To have them work on several Adventures, assign them one by one (each Adventure has one creator). You always keep control of your Adventures, even when they're assigned to a Game Designer.

**If someone opens something that isn't theirs** (for example, through an old link to an Adventure, Mission or Challenge from another account), the Gamifier shows the notice **"You do not have permission on this Adventure…"** and takes them back to the Adventure list. Screens that don't belong to their role show "You do not have permission to open that screen."

![Red notice "You do not have permission on this Adventure" above the Gamifier's Adventure list](/img/gamifier-aviso-sin-permiso.png)

When you delete one of your Game Designers, you go back to your Game Designer list.

:::note Players don't notice a thing
Players keep joining Adventures with their GamePIN, link, QR code or invitation and play as usual (offline too). Manually opening the address of an Adventure they haven't joined doesn't show its content.
:::

## What the Gamifier looks like for a Game Designer

When a Game Designer signs in to the Gamifier, the interface is similar to the Game Master's but with some elements missing:

- The **"New Adventure"** button doesn't appear (they can't create).
- The **store** and the purchase buttons don't appear.
- The **"Raze"** button doesn't appear on Adventures.
- They only see the Adventures assigned to them by their GM(s).
- The side menu doesn't include the Game Designer management section.

:::tip 👑 For the Game Master
The Game Designer role is ideal for trainers who delegate content design to their teaching team, companies with several instructional designers working on the same platform, or agencies that manage Adventures for several clients and need collaborators with limited access.
:::

## Keep learning

- Game Designer licenses and prices: [Tokens and Licenses](./tokens.md).
- Ranking and Game Board (available to the GD): [Metrics](./metricas/index.md).
- Creating Adventures (the step before assigning a GD): [Create an Adventure](./aventuras/crear-aventura.md).
