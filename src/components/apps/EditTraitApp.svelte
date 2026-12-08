<script>
    import { stop } from "../../utils/handlers";
    import UpdateInput from "../fields/UpdateInput.svelte";
    import { resolveDotpath } from "../../utils/paths";
    import ProsemirrorField from "../fields/ProsemirrorField.svelte";
    import { loc } from "../../utils/loc";

    let { doc, path, app } = $props();

    let trait = $derived(resolveDotpath(doc, path, { text: "", level: 0 }));
    let level = $derived(trait.level);

    function setLevel(new_level) {
        doc.update({
            [`${path}.level`]: new_level,
        });
        app.close();
    }

    function remove() {
        let split_path = path.split(".");
        split_path[split_path.length - 1] =
            `-=${split_path[split_path.length - 1]}`;
        let removal_path = split_path.join(".");
        app.close().then(() => {
            doc.update({
                [removal_path]: null,
            });
        });
    }
</script>

<form>
    <UpdateInput {doc} path="{path}.text" name="text" />
    <div class="levels">
        <button
            class={{ invert: level == 0 }}
            onclick={(e) => (stop(e), setLevel(0))}
            aria-label={loc("DS.traits.normal")}
        >
            {loc("DS.traits.normal")}
        </button>
        <button
            class={{ invert: level == 1 }}
            onclick={(e) => (stop(e), setLevel(1))}
            aria-label={loc("DS.traits.defining")}
        >
            {loc("DS.traits.defining")}
        </button>
        <button
            class={{ invert: level == 2 }}
            onclick={(e) => (stop(e), setLevel(2))}
            aria-label={loc("DS.traits.epitome")}
        >
            {loc("DS.traits.epitome")}
        </button>
        <button onclick={(e) => (stop(e), remove())} aria-label={loc("DS.controls.remove")}>
            {loc("DS.controls.remove")}
        </button>
    </div>
    <ProsemirrorField {doc} path="{path}.notes"></ProsemirrorField>
</form>

<style lang="scss">
    .levels {
        display: flex;
        flex-direction: row;
        & > * {
            flex: 1;
        }
    }
</style>
