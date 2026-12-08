<script>
    import { loc } from "../../../utils/loc";

    let { combat, highlighted } = $props();
    let act = $derived(combat.system.act);

    // An array containing [{combatant: combatant, actions: actions}] they can do in this act}
    let combatant_actions = $derived(combat.combatantsByAct[act]);

    const canSeeMoves = (combatant) =>
        combatant.permission >= CONST.DOCUMENT_OWNERSHIP_LEVELS.OBSERVER;
    const canSee = (combatant) =>
        combatant.permission >= CONST.DOCUMENT_OWNERSHIP_LEVELS.LIMITED;
</script>

<div class="combatants">
    {#each combatant_actions as c}
        {#if canSee(c.combatant)}
            <!-- svelte-ignore a11y_click_events_have_key_events -->
            <div
                class={{
                    combatant: true,
                    hovered: c.combatant.token._id == highlighted,
                }}
                onclick={() => c.combatant.ping()}
                role="presentation"
            >
                <div class="header">
                    <img
                        src={c.combatant.thumbnail}
                        alt={c.combatant.name}
                    />
                    <div>
                        <h2 class="clip-text">{c.combatant.name}</h2>
                        <h4>
                            Move a short distance and perform {c.actions} action{c.actions >
                            1
                                ? "s"
                                : ""}
                        </h4>
                    </div>
                </div>
                <ul>
                    {#if !canSeeMoves(c.combatant)}
                        <li>{loc("DS.moves.unknown")}</li>
                    {:else if !c.combatant.hasMovesDefined}
                        <li>{loc("DS.moves.no_defined")}</li>
                    {:else if Object.keys(c.combatant.actor.system.moves[act]).length > 0}
                        {#each Object.values(c.combatant.actor.system.moves[act]) as move}
                            <li>{loc(move.name)}: {loc(move.text)}</li>
                        {/each}
                    {:else}
                        <li>{loc("DS.combat.moves.no_possible")}</li>
                    {/if}
                </ul>
            </div>
        {/if}
    {/each}
</div>

<style lang="scss">
    .combatants {
        display: flex;
        flex-direction: column;
        width: 100%;
    }

    .combatant {
        display: flex;
        flex-direction: column;

        .header {
            display: flex;
            border-bottom: 1px solid black;
            border-top: 1px solid black;
            width: 100%;
            --portrait: 76px;

            div {
                max-width: calc(100% - 76px);
            }

            h2 {
                margin-bottom: 3px;
            }

            img {
                min-width: var(--portrait);
                max-width: var(--portrait);
                max-height: var(--portrait);
                background-color: grey;
            }
        }

        transition: background-color 100ms linear;
        &.hovered {
            background-color: grey;
        }
    }
</style>
