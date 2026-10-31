import { DoomsongDataModel } from "../base.svelte";

const fields = foundry.data.fields;

// Don't extend ActorModel since we don't really intend for these to be fought
export class GuildModel extends DoomsongDataModel {
    static defineSchema() {
        return {
            ...super.defineSchema(),

            // Top level data
            purpose: new fields.StringField({ initial: "" }),
            heirarchy: new fields.StringField({ initial: "" }),

            // For maps, we use a thumbnail from scene.createThumbnail
            maps: new fields.ArrayField(new fields.SchemaField({
                title: new fields.StringField({ initial: "New Map" }),
                thumbnail: new fields.FilePathField(),
                scene: new fields.DocumentUUIDField(), // If cannot be resolved, present an option to generate
            })),

            // Roster can be composed of real and fake actors
            roster: new fields.ArrayField(new fields.TypedSchemaField({
                inline: new fields.SchemaField({
                    name: new fields.StringField({ initial: "" }),
                    rank: new fields.StringField({ initial: "" }),
                    traits: new fields.StringField({ initial: "" }),
                    deceased: new fields.BooleanField({ initial: false }) // Strikethrough the dead
                }),
                actor: new fields.SchemaField({
                    uuid: new fields.DocumentUUIDField(),
                    rank: new fields.StringField({ initial: "" })
                }),
            })),

            contract: new fields.SchemaField({
                // Contract can be either an image or just html
                mode: new fields.StringField({ choices: ["img", "html"], initial: "html" }),
                html: new fields.HTMLField(),
                img: new fields.FilePathField(),
            }),

            // Items in this list will instead be put in the steady supply list
            steady_supply: new fields.SetField(new fields.StringField({ nullable: false, required: true }))
        }
    }
}