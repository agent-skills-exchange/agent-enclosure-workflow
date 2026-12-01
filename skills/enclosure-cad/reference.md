# Registration, passages and execution

The immutable intake record names source revision/hash, units, component
identity, landmark measurements and rigid transform. Record the approved pose
separately from shell dimensions. Do not independently adjust copies of the
same pose in multiple concepts. Never strip a real tall component as a mesh
artefact without comparing the authoritative hardware source.

Internal channels must satisfy project-specific wall/clearance assertions. A
formula such as `max(required_wall, requested_origin)` illustrates a bound, not
a complete geometry proof: also check channel extent, curvature, mating space,
wall intersections and manufacturing tolerance. A bound on its origin alone
cannot prove the whole passage stays inside the body.

Select the actual permitted CAD/render executor before starting a job. Serialise
writers and scarce accelerator/remeshing resources where they contend; do not
invent a universal concurrency limit. The installation's project execution rules
control local versus remote operation. A missing remote dependency does not
authorise a local fallback. This procedural package does not start CAD or services.
