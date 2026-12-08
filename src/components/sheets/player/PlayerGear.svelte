<script>
    import { DoomsongItem } from "../../../documents/item.svelte";
    import { stop } from "../../../utils/handlers";
    import { loc } from "../../../utils/loc";
    import ViewAnything from "../../items/ViewAnything.svelte";
    import ViewArmor from "../../items/ViewArmor.svelte";

    import ViewGear from "../../items/ViewGear.svelte";
    import ViewWeapon from "../../items/ViewWeapon.svelte";
    import { DragArea } from "../../layout/dnd/dnd.svelte";
    import SortableDocumentListActorImpl from "../../layout/dnd/SortableDocumentListActorImpl.svelte";

    let { app, context } = $props();
    let actor = $derived(context.actor);
    let items = $derived(Array.from(context.actor.items.svelte.values()));
    let all_gear = $derived(items.filter((i) => i.type != "ability"));
    let edit = $derived(actor.canUserModify(game.user, "update"));

    function createGear(e, type) {
        stop(e);
        actor.createEmbeddedDocuments("Item", [
            {
                type,
                name: `New ${type}`,
            },
        ]);
    }

    let ready_area = $derived(
        new DragArea({
            document_class: DoomsongItem,
            type: "item",
            collection: actor.items,
            category: "ready",
        }),
    );
    let stowed_area = $derived(
        new DragArea({
            document_class: DoomsongItem,
            type: "item",
            collection: actor.items,
            category: "stowed",
        }),
    );

    let ready_gear = $derived(all_gear.filter((i) => i.system.ready));
    let stowed_gear = $derived(all_gear.filter((i) => !i.system.ready));
    let ready_overencumbered = $derived(
        actor.system.ready_load > actor.system.ready_capacity,
    );
    let stowed_overencumbered = $derived(
        actor.system.stowed_load > actor.system.stowed_capacity,
    );
</script>

<div class="container">
    <div class="row">
        {#snippet child(drag_gear)}
            <ViewAnything doc={drag_gear.doc} {edit} />
        {/snippet}
        <div class="col-6 ready">
            <h1>
                {loc("DS.player.ready_gear")}
                {actor.system.ready_load}
                /
                {actor.system.ready_capacity}

                {#if ready_overencumbered}
                    <i
                        class="fas fa-warning"
                        data-tooltip={loc("DS.player.overencumbered")}
                    ></i>
                {/if}
            </h1>
            <SortableDocumentListActorImpl
                {actor}
                {child}
                documents={ready_gear}
                area={ready_area}
                update_mod={() => ({"system.ready": true})}
            />
        </div>
        <div class="col-6 stowed">
            <h1>
                {loc("DS.player.stowed_gear")}
                {actor.system.stowed_load} /
                {actor.system.stowed_capacity}
                {#if stowed_overencumbered}
                    <i
                        class="fas fa-warning"
                        data-tooltip={loc("DS.player.overencumbered")}
                    ></i>
                {/if}
            </h1>
            <SortableDocumentListActorImpl
                {actor}
                {child}
                documents={stowed_gear}
                area={stowed_area}
                update_mod={() => ({"system.ready": false})}
            />
        </div>
    </div>

    <div class="row">
        <button
            class="col-4"
            aria-label={loc("DS.player.add_gear")}
            onclick={(e) => createGear(e, "gear")}
        >
            {loc("DS.player.add_gear")}
        </button>
        <button
            class="col-4"
            aria-label={loc("DS.player.add_weapon")}
            onclick={(e) => createGear(e, "weapon")}
        >
            {loc("DS.player.add_weapon")}
        </button>
        <button
            class="col-4"
            aria-label={loc("DS.player.add_armor")}
            onclick={(e) => createGear(e, "armor")}
        >
            {loc("DS.player.add_armor")}
        </button>
    </div>
</div>
