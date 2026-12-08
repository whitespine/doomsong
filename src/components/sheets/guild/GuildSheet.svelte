<script>
    import { stop } from "../../../utils/handlers";
    import { loc } from "../../../utils/loc";
    import GuildContract from "./GuildContract.svelte";
    import GuildNotes from "./GuildNotes.svelte";
    import GuildRoster from "./GuildRoster.svelte";
    import GuildScenes from "./GuildScenes.svelte";
    import GuildSupplies from "./GuildSupplies.svelte";
    let { app, context } = $props();
    const TABS = ["scenes", "roster", "supplies", "contract", "notes"];
    let tab = $state("scenes");
    let edit = $state(false);

    function swapTab(e, tab_id) {
        stop(e);
        tab = tab_id;
    }
</script>

<form class="root" onsubmit={stop}>
    <button hidden disabled>Snake Eater</button>
    <div class="tabs">
        {#each TABS as tab_id}
            <button
                class={{ invert: tab_id == tab }}
                onclick={(e) => swapTab(e, tab_id)}
                aria-label={loc(`DS.guild.${tab_id}`)}
            >
                {loc(`DS.guild.${tab_id}`)}
            </button>
        {/each}
        <button
            hidden={![].includes(tab)}
            aria-label={loc("DS.controls.toggle_edit")}
            onclick={(e) => (stop(e), (edit = !edit))}
            class={{ invert: edit }}
        >
            <i class="fas fa-edit"></i>
        </button>
    </div>

    <div class="body">
        {#if tab == "scenes"}
            <GuildScenes {app} {context} />
        {:else if tab == "roster"}
            <GuildRoster {app} {context} />
        {:else if tab == "supplies"}
            <GuildSupplies {app} {context} />
        {:else if tab == "contract"}
            <GuildContract {app} {context} />
        {:else if tab == "notes"}
            <GuildNotes {app} {context} />
        {/if}
    </div>
</form>

<style lang="scss">
    .tabs {
        display: flex;
        flex-direction: row;
        border-bottom: solid black 1px;
        padding-left: 20px;

        button {
            height: 3em;
        }
    }
</style>
