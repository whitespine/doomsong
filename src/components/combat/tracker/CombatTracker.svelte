<script>
    import SetPhase from "./SetPhase.svelte";
    import ActsPhase from "./ActsPhase.svelte";
    import Die from "../../rolls/Die.svelte";
    import BeginPhase from "./BeginPhase.svelte";
    import { loc } from "../../../utils/loc";

    // A clunky bit of state, stands for current combat. Needed to get past svelte "optimization" until theres a proper invalidate rune
    let { context, highlighted } = $props();
    let combat = $derived(context.combat);
</script>

<div class="combat-tracker">
    {#if combat == null}
        <span>No current combat. Toggle combat on tokens to create one.</span>
        <span>{loc(`DS.combat.none`)}</span>
    {:else}
        <h1>
            <span>{loc(`DS.combat.phase.${combat.system.phase}`)}</span>
            {#if combat.system.phase == "acts"}
                <Die value={combat.system.act} />
            {/if}
        </h1>
        <div class="content">
            <div class="phase">
                {#if combat.system.phase == "begin"}
                    <BeginPhase {combat} {highlighted} />
                {:else if combat.system.phase == "set"}
                    <SetPhase {combat} {highlighted} />
                {:else if combat.system.phase == "acts"}
                    <ActsPhase {combat} {highlighted} />
                {:else if combat.system.phase == "retreat"}
                    {@html game.i18n.localize("DS.combat.phase_detail.retreat")}
                {:else if combat.system.phase == "end"}
                    {@html game.i18n.localize("DS.combat.phase_detail.end")}
                {/if}
            </div>
        </div>
        <nav class="phase-controls">
            <button onclick={() => combat.prevPhase()}>Previous</button>
            <button onclick={() => combat.nextPhase()}>Next</button>
            <button onclick={() => combat.endCombat()}>End</button>
        </nav>
    {/if}
</div>

<style lang="scss">
    .combat-tracker {
        display: flex;
        flex-direction: column;
        background-color: white;
        color: black;
        // height: 100%;
        // overflow: hidden auto;
        padding: 5px;
    }

    .phase {
        width: 100%;
    }

    h1 {
        display: flex;
        flex-direction: row;
        align-items: center;
    }

    .content {
        flex: 1;
        display: flex;
        overflow: hidden auto;
    }

    .phase-controls {
        display: flex;
        flex-direction: row;
        width: 100%;
        align-self: end;
        > * {
            flex-grow: 1;
        }
    }
</style>
