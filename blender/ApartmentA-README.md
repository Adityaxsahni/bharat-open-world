# Sagar Nagar – Apartment Block A (Bharat Open World, UE5)

A Mumbai-style mid-rise for the fictional river city of Sagar Nagar. It has a row of
shops on the ground floor and five residential floors above.

![preview](SM_SagarNagar_ApartmentA_preview.png)

| | |
|---|---|
| Footprint | 20 m × 16 m (21.5 × 18.2 m including balconies, awnings and pilasters) |
| Height | 6 floors × 3.4 m = 20.4 m to the roof slab, 24.8 m to the tops of the tanks |
| Units | metres, +Z up. The shopfront faces −Y in Blender. The pivot is at ground level in the centre of the footprint |
| Merged mesh | about 22k verts, 28k tris, 25 materials |
| Collision | `UCX_SM_SagarNagar_ApartmentA_00..02`: the main body, the stair cabin and the shop step |

## Files

| File | What it is |
|---|---|
| `SM_SagarNagar_ApartmentA.fbx` | **Import this into UE5.** One merged static mesh plus its UCX collision |
| `SM_SagarNagar_ApartmentA.glb` | The same mesh as glTF 2.0 binary, with textures embedded (no collision) |
| `SM_SagarNagar_ApartmentA_Kit.fbx` | 24 modular pieces (`SM_Kit_*`), each with its pivot at its own origin, for building variants |
| `SagarNagar_ApartmentA.blend` | Blender source file: the kit, the instanced assembly (hidden), the merged mesh and a preview scene |
| `Textures/` | 18 seamless PBR textures, PNG |
| `source/sagar_textures.py`, `source/sagar_build.py` | Run these in Blender to regenerate the textures and rebuild everything |

## Importing into UE5

1. Import `SM_SagarNagar_ApartmentA.fbx` with the default settings. Keep **Import Uniform Scale = 1.0**: the
   file is in metres and UE converts it to cm. **Auto Generate Collision** can stay off because the UCX
   hulls are picked up automatically. Enable **Nanite** if you like (there are no masked or translucent materials).
2. Open each `T_*_N` normal map and tick **Flip Green Channel**. The maps are OpenGL (+Y), the
   Blender/glTF convention.
3. The FBX brings in base colour and normal maps. For full PBR, create one master material that samples
   `_BC`, `_N` and `_ORM` (R = AO, G = Roughness, B = Metallic). Set the `_ORM` textures to
   *Masks (no sRGB)*, then make Material Instances per surface:

| Material slot | BC | N | ORM |
|---|---|---|---|
| M_PaintedConcrete_Peach / Cream, M_Plaster_Grey, M_RoofConcrete | `T_PaintedConcrete_<Peach/Cream/Grey>_BC`, `T_RoofConcrete_BC` | `T_PaintedConcrete_N` | `T_PaintedConcrete_ORM` |
| M_ShutterMetal | `T_ShutterMetal_BC` | `T_ShutterMetal_N` | `T_ShutterMetal_ORM` |
| M_AwningTin_Blue / Green / Red | `T_AwningTin_<colour>_BC` | `T_AwningTin_N` | `T_AwningTin_ORM` |
| M_ShopGoods | `T_ShopGoods_BC` | – | – |

All other slots (glass, aluminium, railing, steel, wood, tank plastic, AC unit, PVC, signs, interior, tube
light) use flat colours, so the imported constants are enough. Give `M_TubeLight` an emissive value of
about 5–10 for lit shop interiors at night.

### Texel density
On the merged mesh the walls use world-space UVs with a 3 m tile (2048 px, about 680 px/m), so the paint
continues across module joins. Kit pieces use local UVs with a 4 m tile, so modules placed on a 4 m grid
line up without seams. The shutter tiles at 1 m, the awnings at 1.5 m and the shop goods at 1 m.

## The kit (4 m × 3.4 m facade grid, exterior faces −Y, interior side +Y)

`Wall_Window`, `Wall_Balcony`, `Wall_Vent`, `Wall_Vent_GF`, `Wall_Entrance_GF`, `Shop_Open`,
`Shop_HalfShutter`, `Shop_Closed`, `ShopSign_<colour>` ×5, `Awning_<colour>` ×3, `FloorBand`, `Parapet`,
`CornerPilaster` (3.4 m), `CornerPilaster_Roof`, `Prop_WaterTank1000L`, `Prop_ACUnit`, `Roof_Mumty`,
`DrainPipes`.

Place wall modules every 4 m along a facade. Rotate them 90°, 180° or −90° for the other sides. Put a
FloorBand on every floor line and a CornerPilaster at each outer corner, offset 0.2 m inward on both axes.

## Known limits / next steps
- No LODs. Use Nanite, or let UE auto-generate LODs.
- Shop signs are plain colour panels. Add decals with Devanagari or English shop names in UE.
- Larger weathering, such as streaks under each sill and splash dirt at the base, is best added with UE
  decals or a vertex-colour mask in the master material.
- The windows are opaque dark glass with no interiors. An interior-mapping material could replace
  `M_WindowGlass` later.
