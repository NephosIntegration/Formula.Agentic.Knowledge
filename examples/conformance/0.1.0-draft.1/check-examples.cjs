/**
 * Exercises the FAK draft's synthetic examples using preinstalled AJV and YAML.
 *
 * Run from any directory with: node check-examples.cjs <tool-directory>
 * Supply the dedicated tool directory described in specification/versions/0.1.0-draft.1/VERIFICATION.md.
 * It contains pinned AJV and YAML packages installed outside this repository.
 * The script loads local schemas and known fixtures. Failure throws and exits
 * nonzero. It makes no network requests and never modifies knowledge. Its
 * parser probes inspect specific fixtures. They are not a FAK parsing or
 * authorization implementation and must not be used on untrusted inputs.
 */
'use strict';

const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const toolDirectory = process.argv[2];
assert(toolDirectory && path.isAbsolute(toolDirectory), 'Supply an absolute tool directory');
const tool = (name) => require(path.join(toolDirectory, 'node_modules', name));
const Ajv = tool('ajv/dist/2020').default;
const YAML = tool('yaml');
// The corpus directory names the exact contract revision. Register schemas
// from that publication unit rather than whichever draft an index designates.
const repo = path.resolve(__dirname, '..', '..', '..');
const version = path.basename(__dirname);
const corpus = path.join('examples', 'conformance', version);
const publication = path.join('specification', 'versions', version);

const read = (filename) => fs.readFileSync(filename, 'utf8');
const json = (filename) => JSON.parse(read(filename));

/**
 * Registers every local schema before compiling records. Absolute schema IDs
 * identify references without requiring access to the network. AJV validates
 * each schema against its Draft 2020-12 metaschema on registration.
 */
function checkSchemaExamples() {
  const ajv = new Ajv({ strict: true, allErrors: true });
  const schemas = {};
  for (const name of ['common', 'manifest', 'registry', 'catalog-entry', 'managed-source']) {
    const schema = json(path.join(repo, publication, 'schemas', name + '.schema.json'));
    schemas[name] = schema.$id;
    ajv.addSchema(schema);
  }

  const cases = json(path.join(__dirname, 'structural-cases.json'));
  for (const { id, schema, valid, record } of cases) {
    const validate = ajv.getSchema(schemas[schema]);
    assert(validate, 'No schema for ' + id);
    assert.equal(validate(record), valid, id + ' ' + ajv.errorsText(validate.errors));
  }
  console.log(cases.length + ' projected structural cases matched their schema expectations');

  // These paths explicitly select known examples. This list deliberately does
  // not simulate directory enumeration, resolve references or open locators.
  const projections = [
    ['manifest', 'x-fak-knowledge-base', ['knowledge.md', path.join(corpus, 'fixture/base/knowledge.md'),
      path.join(corpus, 'fixture/peer/knowledge.md')]],
    ['registry', 'x-fak-registry', ['registry.md', 'examples/feasibility/registry.md',
      path.join(corpus, 'fixture/registry.md')]],
    ['catalog-entry', 'x-fak-catalog-entry', ['fixture/base/catalog/procedures/manual.md',
      'fixture/base/catalog/terms.md', 'fixture/base/catalog/feedback.md',
      'fixture/peer/catalog/manual.md', 'fixture/peer/catalog/former-terms.md']
      .map((file) => path.join(corpus, file))],
    ['managed-source', 'x-fak-source-id', [path.join(corpus, 'fixture/base/docs/manual%20notes.md'),
      path.join(corpus, 'fixture/base/docs/terms.md'), path.join(publication, 'SPEC.md'), 'specification/README.md']],
  ];
  let checked = 0;
  for (const [schema, extension, files] of projections) {
    for (const file of files) {
      const lines = read(path.join(repo, file)).split(/\r?\n/);
      const closing = lines.indexOf('---', 1);
      assert(lines[0] === '---' && closing > 0, 'Frontmatter missing in ' + file);
      const header = YAML.parse(lines.slice(1, closing).join('\n'), { schema: 'core', merge: false });
      const record = schema === 'managed-source' ? { [extension]: header[extension] } : { ...header[extension] };
      if (schema !== 'managed-source') {
        for (const key of ['title', 'description']) {
          assert(!Object.hasOwn(record, key), 'Duplicated discovery field in ' + file);
          if (Object.hasOwn(header, key)) record[key] = header[key];
        }
      }
      const validate = ajv.getSchema(schemas[schema]);
      assert(validate(record), file + ' ' + ajv.errorsText(validate.errors));
      checked++;
    }
  }
  console.log(checked + ' explicitly selected OKF projections passed structural checks');
}

/**
 * Demonstrates YAML parser behavior on the controlled examples. Probe each
 * specific condition so a parser warning or JS representation cannot be
 * mistaken for general FAK acceptance. Only the resource case lowers the
 * library alias limit. No universal resource threshold is implied.
 */
function checkYAMLExamples() {
  const cases = json(path.join(__dirname, 'yaml-cases.json'));
  for (const { id, yaml, logical } of cases) {
    const doc = YAML.parseDocument(yaml, { schema: 'core', merge: false, uniqueKeys: true });
    switch (id) {
      case 'core-alias-literal-merge':
        assert.deepEqual(doc.toJS(), logical);
        break;
      case 'duplicate-key':
        assert(doc.errors.some((error) => error.code === 'DUPLICATE_KEY'));
        break;
      case 'unresolved-custom-tag':
        assert([...doc.errors, ...doc.warnings].some((finding) => finding.code === 'TAG_RESOLVE_FAILED'));
        break;
      case 'cyclic-alias': {
        const value = doc.toJS().value;
        assert.equal(value[0], value);
        break;
      }
      case 'nonfinite':
        assert.equal(doc.toJS().value, Infinity);
        break;
      case 'non-string-key':
        assert(doc.toJS({ mapAsMap: true }).has(42));
        break;
      case 'resource-limit':
        assert.throws(() => doc.toJS({ maxAliasCount: 0 }), /alias/i);
        break;
      default:
        assert.fail('Unrecognized fixture ' + id);
    }
  }
  console.log(cases.length + ' YAML parser probes matched their specific expectations');
}

checkSchemaExamples();
checkYAMLExamples();
